const jwt = require('jsonwebtoken');

const JWT_SECRET = process.env.JWT_SECRET || 'demo-secret-change-in-production';

const userToken = jwt.sign(
  {
    userId: 1,
    email: 'user1@test.com',
    role: 'user'
  },
  JWT_SECRET,
  { expiresIn: '15m' }
);

const adminToken = jwt.sign(
  {
    userId: 3,
    email: 'admin@test.com',
    role: 'admin'
  },
  JWT_SECRET,
  { expiresIn: '15m' }
);

console.log('\nUser token:\n');
console.log(userToken);

console.log('\nAdmin token:\n');
console.log(adminToken);
