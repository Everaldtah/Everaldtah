// usage: node render.cjs <resvg-js module dir> <in.svg> <out.png> [width]
const fs = require('fs');
const [, , modDir, input, output, width] = process.argv;
const { Resvg } = require(modDir);
const svg = fs.readFileSync(input, 'utf8');
const r = new Resvg(svg, {
  fitTo: width ? { mode: 'width', value: Number(width) } : { mode: 'original' },
  font: { loadSystemFonts: true, defaultFontFamily: 'Segoe UI' },
  background: 'rgba(0,0,0,0)',
});
const png = r.render().asPng();
fs.writeFileSync(output, png);
console.log(`${output}: ${png.length >> 10} KiB`);
