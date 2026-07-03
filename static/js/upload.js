const fileInput = document.getElementById("logfile");
const fileName = document.getElementById("file-name");

fileInput.addEventListener("change", () => {

    if(fileInput.files.length > 0){

        const file = fileInput.files[0];

        const extension = file.name.split(".").pop().toLowerCase();

        if(extension !== "log" && extension !== "txt"){

            alert("Only .log and .txt files are allowed.");

            fileInput.value = "";

            fileName.textContent = "No file selected";

            return;

        }

        fileName.textContent = file.name;

    }

});