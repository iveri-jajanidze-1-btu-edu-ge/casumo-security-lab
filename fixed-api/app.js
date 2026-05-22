const express = require('express');
const jwt = require('jsonwebtoken');
const helmet = require('helmet');
const rateLimit = require('express-rate-limit');
const crypto = require('crypto');
const bcrypt = require('bcryptjs');

const app = express();

app.use(express.json());
app.use(helmet());

app.use((req, res, next) => {
  const incomingCorrelationId = req.headers['x-correlation-id'];
  req.correlationId = incomingCorrelationId || crypto.randomUUID();
  res.setHeader('X-Correlation-ID', req.correlationId);
  next();
});

const JWT_SECRET = process.env.JWT_SECRET || 'demo-secret-change-in-production';

const users = [
  {
    id: 1,
    email: 'user1@test.com',
    passwordHash: bcrypt.hashSync('UserPass123!', 10),
    role: 'user',
    balance: 100,
    kycStatus: 'approved',
    internalRiskScore: 22
  },
  {
    id: 2,
    email: 'user2@test.com',
    passwordHash: bcrypt.hashSync('UserPass456!', 10),
    role: 'user',
    balance: 250,
    kycStatus: 'manual_review',
    internalRiskScore: 78
  },
  {
    id: 3,
    email: 'admin@test.com',
    passwordHash: bcrypt.hashSync('AdminPass123!', 10),
    role: 'admin',
    balance: 999,
    kycStatus: 'approved',
    internalRiskScore: 5
  }
];

const sensitiveActionLimiter = rateLimit({
  windowMs: 60 * 1000,
  max: 10,
  standardHeaders: true,
  legacyHeaders: false
});

const loginLimiter = rateLimit({
  windowMs: 60 * 1000,
  max: 5,
  standardHeaders: true,
  legacyHeaders: false
});

function auditLog(req, event) {
  console.log(JSON.stringify({
    timestamp: new Date().toISOString(),
    correlationId: req.correlationId,
    sourceIp: req.ip,
    method: req.method,
    path: req.path,
    ...event
  }));
}

function authenticate(req, res, next) {
  try {
    const header = req.headers.authorization || '';
    const token = header.replace('Bearer ', '');

    req.user = jwt.verify(token, JWT_SECRET);
    next();
  } catch {
    return res.status(401).json({ error: 'Unauthorized' });
  }
}

function requireAdmin(req, res, next) {
  if (req.user.role !== 'admin') {
    auditLog(req, {
      action: 'ADMIN_ACCESS_DENIED',
      actor: req.user.userId
    });

    return res.status(403).json({ error: 'Forbidden' });
  }

  next();
}

app.get('/health', (req, res) => {
  res.json({ status: 'ok', service: 'fixed-api' });
});

app.post('/api/login', loginLimiter, (req, res) => {
  const email = String(req.body.email || '');
  const password = String(req.body.password || '');

  const user = users.find(u => u.email === email);

  if (!user || !bcrypt.compareSync(password, user.passwordHash)) {
    auditLog(req, {
      action: 'LOGIN_FAILED',
      email,
      result: 'failure'
    });

    return res.status(401).json({ error: 'Invalid credentials' });
  }

  const token = jwt.sign(
    {
      userId: user.id,
      email: user.email,
      role: user.role
    },
    JWT_SECRET,
    { expiresIn: '15m' }
  );

  auditLog(req, {
    action: 'LOGIN_SUCCESS',
    actor: user.id,
    result: 'success'
  });

  res.json({
    token,
    tokenType: 'Bearer',
    expiresIn: '15m'
  });
});

app.get('/api/me/profile', authenticate, (req, res) => {
  const user = users.find(u => u.id === req.user.userId);

  if (!user) {
    return res.status(404).json({ error: 'User not found' });
  }

  res.json({
    id: user.id,
    email: user.email,
    balance: user.balance
  });
});

app.post('/api/withdraw', authenticate, sensitiveActionLimiter, (req, res) => {
  const amount = Number(req.body.amount);

  if (!Number.isFinite(amount) || amount <= 0 || amount > 1000) {
    return res.status(400).json({ error: 'Invalid withdrawal amount' });
  }

  const user = users.find(u => u.id === req.user.userId);

  if (!user) {
    return res.status(404).json({ error: 'User not found' });
  }

  if (user.balance < amount) {
    return res.status(400).json({ error: 'Insufficient balance' });
  }

  user.balance = user.balance - amount;

  auditLog(req, {
    action: 'WITHDRAWAL_REQUEST',
    actor: req.user.userId,
    amount,
    result: 'success'
  });

  res.json({
    success: true,
    userId: user.id,
    newBalance: user.balance
  });
});

app.post('/api/admin/update-balance', authenticate, requireAdmin, sensitiveActionLimiter, (req, res) => {
  const userId = Number(req.body.userId);
  const balance = Number(req.body.balance);

  if (!Number.isInteger(userId) || !Number.isFinite(balance) || balance < 0) {
    return res.status(400).json({ error: 'Invalid input' });
  }

  const user = users.find(u => u.id === userId);

  if (!user) {
    return res.status(404).json({ error: 'User not found' });
  }

  user.balance = balance;

  auditLog(req, {
    action: 'ADMIN_UPDATE_BALANCE',
    actor: req.user.userId,
    targetUser: userId,
    result: 'success'
  });

  res.json({
    success: true,
    updatedUserId: userId
  });
});

app.get('/api/message', (req, res) => {
  const name = String(req.query.name || 'guest');

  res.json({
    message: `Hello ${name}`
  });
});

app.listen(3001, () => {
  console.log('Fixed API running on http://localhost:3001');
});
