const express = require('express');
const jwt = require('jsonwebtoken');

const app = express();
app.use(express.json());

const users = [
  {
    id: 1,
    email: 'user1@test.com',
    role: 'user',
    balance: 100,
    kycStatus: 'approved',
    internalRiskScore: 22
  },
  {
    id: 2,
    email: 'user2@test.com',
    role: 'user',
    balance: 250,
    kycStatus: 'manual_review',
    internalRiskScore: 78
  },
  {
    id: 3,
    email: 'admin@test.com',
    role: 'admin',
    balance: 999,
    kycStatus: 'approved',
    internalRiskScore: 5
  }
];

app.get('/health', (req, res) => {
  res.json({ status: 'ok', service: 'vulnerable-api' });
});

// Issue 1: no authentication / IDOR / excessive data exposure
app.get('/api/users/:id/profile', (req, res) => {
  const user = users.find(u => u.id == req.params.id);

  if (!user) {
    return res.status(404).json({ error: 'User not found' });
  }

  res.json(user);
});

// Issue 2: user-controlled financial action / no auth / no business validation
app.post('/api/withdraw', (req, res) => {
  const user = users.find(u => u.id == req.body.userId);

  if (!user) {
    return res.status(404).json({ error: 'User not found' });
  }

  user.balance = user.balance - req.body.amount;

  res.json({
    success: true,
    userId: user.id,
    newBalance: user.balance
  });
});

// Issue 3: JWT decoded but not verified / admin action insecure
app.post('/api/admin/update-balance', (req, res) => {
  const header = req.headers.authorization || '';
  const token = header.replace('Bearer ', '');
  const decoded = jwt.decode(token);

  if (!decoded || decoded.role !== 'admin') {
    return res.status(403).json({ error: 'Forbidden' });
  }

  const user = users.find(u => u.id == req.body.userId);

  if (!user) {
    return res.status(404).json({ error: 'User not found' });
  }

  user.balance = req.body.balance;

  res.json({
    success: true,
    updatedUser: user,
    updatedBy: decoded.email
  });
});

// Issue 4: unsafe reflected input
app.get('/api/message', (req, res) => {
  const name = req.query.name || 'guest';
  res.send(`<h1>Hello ${name}</h1>`);
});

app.listen(3000, () => {
  console.log('Vulnerable API running on http://localhost:3000');
});
