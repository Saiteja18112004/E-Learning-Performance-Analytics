const container = document.getElementById("data-container");

const labels = JSON.parse(container.dataset.labels);
const values = JSON.parse(container.dataset.values);

const completionLabels = JSON.parse(container.dataset.completionLabels);
const completionValues = JSON.parse(container.dataset.completionValues);

const timeSpent = JSON.parse(container.dataset.time);
const quizScores = JSON.parse(container.dataset.scores);


// Course Chart

new Chart(
document.getElementById("courseChart"),
{
type:"bar",
data:{
labels:labels,
datasets:[{
label:"Average Score",
data:values,
backgroundColor:"#4e73df"
}]
}
}
);


// Completion Chart

new Chart(
document.getElementById("completionChart"),
{
type:"doughnut",
data:{
labels:completionLabels,
datasets:[{
data:completionValues,
backgroundColor:["#1cc88a","#e74a3b"]
}]
}
}
);


// Time vs Score

new Chart(
document.getElementById("timeChart"),
{
type:"line",
data:{
labels:timeSpent,
datasets:[{
label:"Quiz Score",
data:quizScores,
borderColor:"#f6c23e",
fill:false
}]
}
}
);