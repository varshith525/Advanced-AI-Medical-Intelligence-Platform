const API = "http://127.0.0.1:8000/reports";

const table =
document.getElementById("reportsTable");

async function loadReports(){

const response =
await fetch(API);

const reports =
await response.json();

table.innerHTML="";

reports.forEach(report=>{

table.innerHTML +=`

<tr>

<td>${report.id}</td>

<td>${report.filename}</td>

<td>${report.prediction}</td>

<td>${report.confidence}%</td>

<td>${report.created_at}</td>

<td>

<button onclick="viewReport(${report.id})">

View

</button>

<button onclick="deleteReport(${report.id})">

Delete

</button>

</td>

</tr>

`;

});

}

async function viewReport(id){

const response =
await fetch(
"http://127.0.0.1:8000/report/"+id
);

const report =
await response.json();

alert(report.ai_report);

}

async function deleteReport(id){

if(!confirm("Delete report?")) return;

await fetch(

"http://127.0.0.1:8000/reports/"+id,

{

method:"DELETE"

}

);

loadReports();

}

loadReports();

const search =
document.getElementById("searchReport");

search.addEventListener("keyup",()=>{

const value=
search.value.toLowerCase();

const rows=
table.querySelectorAll("tr");

rows.forEach(row=>{

row.style.display=

row.innerText
.toLowerCase()
.includes(value)

?

""

:

"none";

});

});