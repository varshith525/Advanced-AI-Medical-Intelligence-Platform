console.log("DASHBOARD JS LOADED");
// ======================================
// MediAI Pro Dashboard JS
// ======================================


const API_URL =
"http://127.0.0.1:8000";



// ===============================
// Load Analytics Data
// ===============================


async function loadAnalytics(){


try{


const response =
await fetch(
API_URL + "/analytics"
);



const data =
await response.json();

console.log("ANALYTICS DATA:", data);




document.getElementById(
"totalScans"
).innerHTML =
data.total_scans;



document.getElementById(
"normalCases"
).innerHTML =
data.normal_cases;



document.getElementById(
"pneumoniaCases"
).innerHTML =
data.pneumonia_cases;



document.getElementById(
"averageConfidence"
).innerHTML =
data.average_confidence + "%";



}


catch(error){


console.log(
"Analytics Error",
error
);


}



}






// ===============================
// Prediction Chart
// ===============================


const chartElement =
document.getElementById(
"predictionChart"
);



if(chartElement){



new Chart(
chartElement,
{


type:"line",


data:{


labels:[
"Mon",
"Tue",
"Wed",
"Thu",
"Fri",
"Sat",
"Sun"
],



datasets:[

{


label:
"Chest X-Ray Predictions",



data:[
5,
10,
8,
15,
20,
18,
25
],



borderWidth:3


}


]


},



options:{


responsive:true



}



}

);



}








// ===============================
// Start
// ===============================


window.addEventListener(
"load",
()=>{


loadAnalytics();


}

);