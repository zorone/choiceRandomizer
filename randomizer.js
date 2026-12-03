function getRandomInt(max) {
  return Math.floor(Math.random() * max);
}

let seed = Date.now();
let transition = new Number();
let result = "";
for(let i=0; i<200; i++) {
  let j = i % 4;
  let k = seed % 4;
  result += `${i+1}. ${k+1}\n`;
  if(i == 0) transition = controlArr[j][k];
  else if(transition > 0) transition = controlArr[j][k];
  else transition = controlArr[k][j];
  seed = seed + multiplierArr[i%7]*getRandomInt(2)*transition

let blob = new Blob([result], { type: 'text/plain;charset=utf-8;' });
if (navigator.msSaveBlob) {
    navigator.msSaveBlob(blob, fName);
} else {
    var link = document.createElement("a");
    if (link.download !== undefined) {
        var url = window.URL.createObjectURL(blob);
        link.setAttribute("href", url);
        link.setAttribute("download", fName);
        link.style.visibility = 'hidden';
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        window.URL.revokeObjectURL(url);
    }
}
