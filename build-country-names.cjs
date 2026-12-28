const fs = require('node:fs');
const iso=JSON.parse(fs.readFileSync('/usr/share/iso-codes/json/iso_3166-1.json','utf8'))['3166-1'];
const langs=["es", "pt", "fr", "de", "ja", "zh", "ar", "hi", "ko", "zh-Hant", "ru", "uk", "my", "fa", "am", "ur", "sw", "kn", "mr", "pa", "ta", "te", "it", "el", "ro", "sv", "pl", "lv", "gu", "so", "he", "tl", "ps", "ti", "th", "km", "ml", "si", "bn", "ne", "ig", "yo", "zu", "xh", "af", "hy", "vi", "nb", "lt", "be", "ka", "mn", "az", "tr", "uz", "rw", "tk", "kk", "ky", "tt", "lo"];
const names={};
for(const locale of langs){
 if(locale==='en'||!Intl.DisplayNames.supportedLocalesOf([locale]).length) continue;
 const n=new Intl.DisplayNames([locale],{type:'region',fallback:'none'});
 const terms={};
 for(const {alpha_2,alpha_3} of iso){const v=n.of(alpha_2);if(v&&v!==alpha_2)terms[alpha_3]=v;}
 if(Object.keys(terms).length)names[locale]=terms;
}
fs.writeFileSync('country_names.json',JSON.stringify({icu:process.versions.icu,names},null,0)+'\n');
console.log(Object.keys(names).length, Object.keys(names).join(','), Object.keys(names.zh).length)
