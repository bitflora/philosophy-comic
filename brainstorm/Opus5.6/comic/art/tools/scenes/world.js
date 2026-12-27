// Shared outdoor sky for any scene: low amber sun, eight nested rings, flat cloud. Append to a scene's glsl.
// SUN is Fireward. Keep one value for a whole outdoor sequence and turn the camera and people instead.
const fs=require('fs');const src=fs.readFileSync(__dirname+'/p4.js','utf8');
module.exports.SKY=src.slice(src.indexOf('vec4 sky('),src.indexOf('`,\npose'));
module.exports.SUN=[.40,.23,.88];
