import fs from 'fs'; import {feature} from 'topojson-client'; import {geoMercator,geoPath} from 'd3-geo';
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json'));
const jp=feature(w,w.objects.countries).features.find(f=>f.properties.name==='Japan');
// solo las islas principales
const polys=jp.geometry.coordinates.filter(p=>{const xs=p[0].map(c=>c[0]),ys=p[0].map(c=>c[1]);const a=(Math.max(...xs)-Math.min(...xs))*(Math.max(...ys)-Math.min(...ys));return a>0.12&&Math.min(...ys)>30;});
const g={type:'Feature',geometry:{type:'MultiPolygon',coordinates:polys}};
const pr=geoMercator().fitSize([760,820],g); const p=geoPath(pr);
const cities={Nagoya:[136.9,35.18],Tokio:[139.69,35.69],Osaka:[135.5,34.69],Sapporo:[141.35,43.06],Sendai:[140.87,38.27],Hiroshima:[132.46,34.39],Fukuoka:[130.4,33.59],Kagoshima:[130.56,31.6],Niigata:[139.04,37.9],Aomori:[140.74,40.82],Kochi:[133.53,33.56],Kanazawa:[136.66,36.56],Asahikawa:[142.37,43.77],Kushiro:[144.38,42.98]};
const c=Object.fromEntries(Object.entries(cities).map(([k,v])=>[k,pr(v).map(n=>Math.round(n))]));
fs.writeFileSync('src/japon.json',JSON.stringify({d:p(g).replace(/(\d+\.\d)\d+/g,'$1'),cities:c}));
console.log(p.bounds(g),c,fs.statSync('src/japon.json').size);
