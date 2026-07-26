// =====================================================
// MediAI Pro - AI Scan JavaScript
// FastAPI + EfficientNetB0 + Grad-CAM + Gemini
// =====================================================


console.log("SCAN JS STARTED");



const API_URL =
"http://127.0.0.1:8000/predict";



// ===============================
// HTML Elements
// ===============================


const imageInput =
document.getElementById("imageInput");


const predictBtn =
document.getElementById("predictBtn");


const previewImage =
document.getElementById("previewImage");


const predictionText =
document.getElementById("prediction");


const confidenceText =
document.getElementById("confidence");


const gradcamImage =
document.getElementById("gradcamImage");


const reportText =
document.getElementById("reportText");



console.log({

imageInput,
predictBtn,
previewImage,
predictionText,
confidenceText,
gradcamImage,
reportText

});




// ===============================
// Restore Previous Result
// ===============================


window.addEventListener(
"load",
()=>{


const oldPrediction =
localStorage.getItem(
"prediction"
);


const oldConfidence =
localStorage.getItem(
"confidence"
);


const oldReport =
localStorage.getItem(
"report"
);


const oldGradcam =
localStorage.getItem(
"gradcam"
);



if(oldPrediction){


predictionText.innerHTML =
oldPrediction;



confidenceText.innerHTML =
oldConfidence + "%";



reportText.innerHTML =
oldReport.replace(
/\n/g,
"<br>"
);



gradcamImage.src =
oldGradcam;



console.log(
"Previous result restored"
);


}


});







// ===============================
// Image Preview
// ===============================


imageInput.addEventListener(
"change",
()=>{


const file =
imageInput.files[0];


if(file){


previewImage.src =
URL.createObjectURL(file);


}


});









// ===============================
// Predict Button
// ===============================


predictBtn.addEventListener(
"click",
async function(e){


e.preventDefault();


console.log(
"ANALYZE CLICKED"
);



const file =
imageInput.files[0];



if(!file){


alert(
"Please upload Chest X-Ray image"
);


return;


}




// Loading


predictionText.innerHTML =
"Analyzing...";


confidenceText.innerHTML =
"Please wait...";


reportText.innerHTML =
"Generating AI medical report...";



predictBtn.disabled =
true;


predictBtn.innerHTML =
"Analyzing...";







const formData =
new FormData();


formData.append(
"file",
file
);






try{


const response =
await fetch(
API_URL,
{

method:"POST",

body:formData

}

);





if(!response.ok){

throw new Error(
"API ERROR"
);

}




const data =
await response.json();



console.log(
"API RESPONSE",
data
);






// ===============================
// Show Prediction
// ===============================


predictionText.innerHTML =
data.prediction;



confidenceText.innerHTML =
data.confidence + "%";






// ===============================
// Show GradCAM
// ===============================


if(data.gradcam){


gradcamImage.src =
data.gradcam +
"?time=" +
Date.now();


}







// ===============================
// Show Report
// ===============================


if(data.report){


reportText.innerHTML =
data.report.replace(
/\n/g,
"<br>"
);


}

else{


reportText.innerHTML =
"No report generated";


}







// ===============================
// Save Result
// ===============================


localStorage.setItem(
"prediction",
data.prediction
);


localStorage.setItem(
"confidence",
data.confidence
);


localStorage.setItem(
"report",
data.report
);


localStorage.setItem(
"gradcam",
data.gradcam
);




console.log(
"RESULT SAVED"
);



}




catch(error){



console.error(
"ERROR:",
error
);



predictionText.innerHTML =
"Server Error";


confidenceText.innerHTML =
"--";


reportText.innerHTML =
"Unable to connect with backend";



}




finally{


predictBtn.disabled =
false;


predictBtn.innerHTML =
"Analyze X-Ray";


}



});






// ===============================
// Detect Unexpected Reset
// ===============================


const observer =
new MutationObserver(()=>{


console.log(
"Prediction changed:",
predictionText.innerHTML
);


});



observer.observe(
predictionText,
{
childList:true,
subtree:true
}
);




console.log(
"SCAN JS READY"
);