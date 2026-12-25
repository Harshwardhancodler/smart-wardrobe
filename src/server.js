// Smart Wardrobe REST API (Node.js + Express)
// GET /recommend?temp=18&condition=rain&occasion=office
const express = require('express');
const app = express();
const wardrobe = [
  { name: 'Cotton T-shirt + jeans', warmth: 2, rainOk: false, occasions: ['casual', 'college'] },
  { name: 'Hoodie + joggers', warmth: 4, rainOk: true, occasions: ['casual', 'travel'] },
  { name: 'Formal shirt + trousers', warmth: 3, rainOk: true, occasions: ['office', 'interview'] },
  { name: 'Rain jacket + shorts', warmth: 2, rainOk: true, occasions: ['casual', 'travel'] },
];
function idealWarmth(t) { return t >= 30 ? 1 : t >= 24 ? 2 : t >= 18 ? 3 : t >= 12 ? 4 : 5; }
app.get('/recommend', (req, res) => {
  const temp = Number(req.query.temp || 28);
  const condition = req.query.condition || 'sunny';
  const occasion = req.query.occasion || 'casual';
  const target = idealWarmth(temp);
  const ranked = wardrobe.map(item => {
    let score = 10 - Math.abs(item.warmth - target) * 2;
    if (condition === 'rain' && !item.rainOk) score -= 5;
    if (item.occasions.includes(occasion)) score += 3;
    return { ...item, score };
  }).sort((a, b) => b.score - a.score);
  res.json({ temp, condition, occasion, recommendations: ranked.slice(0, 3) });
});
app.listen(3000, () => console.log('Smart Wardrobe API on http://localhost:3000'));
