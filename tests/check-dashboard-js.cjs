const fs = require('node:fs');
const vm = require('node:vm');

const html = fs.readFileSync('market_dna/static/dashboard.html', 'utf8');
const scripts = [...html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi)];
if (scripts.length === 0) {
  throw new Error('dashboard.html contains no inline script');
}
for (const [index, match] of scripts.entries()) {
  new vm.Script(match[1], { filename: `dashboard-inline-${index + 1}.js` });
}
process.stdout.write(`Dashboard JavaScript syntax: PASS (${scripts.length} inline script block(s))\n`);
