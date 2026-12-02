console.log('JavaScript: Number.isInteger(true) =', Number.isInteger(true));
console.log('JavaScript: true === 1 =', true === 1);
const seen = [];
console.log('JavaScript some result:', [1, 2, 3].some(x => { seen.push(x); return x === 2; }));
console.log('JavaScript values inspected:', JSON.stringify(seen));
