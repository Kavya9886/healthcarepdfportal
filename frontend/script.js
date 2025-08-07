const API = "http://localhost:5000";

document.getElementById("uploadForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  const fileInput = document.getElementById("fileInput");
  const file = fileInput.files[0];

  if (!file || file.type !== "application/pdf") {
    alert("Please upload a valid PDF file.");
    return;
  }

  const formData = new FormData();
  formData.append("file", file);

  try {
    const response = await fetch(`${API}/documents/upload`, {
      method: "POST",
      body: formData,
    });

    const result = await response.json();
    if (response.ok) {
      alert(result.message);
      fileInput.value = '';
      loadFiles();
    } else {
      alert(result.error || "Upload failed.");
    }
  } catch (err) {
    alert("Error uploading file.");
  }
});

async function loadFiles() {
  const res = await fetch(`${API}/documents`);
  const files = await res.json();
  const list = document.getElementById("fileList");
  list.innerHTML = "";

  files.forEach(file => {
    const div = document.createElement("div");
    div.className = "file-item";
    div.innerHTML = `
      <strong>${file.filename}</strong> (${(file.filesize / 1024).toFixed(1)} KB)
      <br>
      <button onclick="downloadFile(${file.id})">Download</button>
      <button onclick="deleteFile(${file.id})">Delete</button>
    `;
    list.appendChild(div);
  });
}

async function downloadFile(id) {
  window.open(`${API}/documents/${id}`, "_blank");
}

async function deleteFile(id) {
  if (!confirm("Are you sure you want to delete this file?")) return;

  const res = await fetch(`${API}/documents/${id}`, {
    method: "DELETE",
  });

  const result = await res.json();
  alert(result.message || result.error);
  loadFiles();
}

loadFiles();
