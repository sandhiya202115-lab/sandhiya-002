async function analyze() {
    let raw = document.getElementById("taskInput").value;

    try {
        let tasks = JSON.parse(raw);

        const res = await fetch("http://127.0.0.1:8000/api/tasks/analyze/", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(tasks)
        });

        let data = await res.json();
        document.getElementById("output").innerHTML = JSON.stringify(data, null, 2);

    } catch (err) {
        alert("Invalid JSON");
    }
}
