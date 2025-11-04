const video = document.getElementById("camera");

navigator.mediaDevices.getUserMedia({ video: true })
  .then(stream => video.srcObject = stream)
  .catch(err => console.log("Camera access denied", err));

async function captureFace() {
  const canvas = document.createElement("canvas");
  canvas.width = video.videoWidth;
  canvas.height = video.videoHeight;
  const ctx = canvas.getContext("2d");
  ctx.drawImage(video, 0, 0);

  canvas.toBlob(async (blob) => {
    const formData = new FormData();
    formData.append("image", blob, "face.jpg");
    formData.append("user_id", localStorage.getItem("user_id"));

    const res = await fetch(`${backend}/register_face`, {
      method: "POST",
      body: formData,
    });
    const data = await res.json();
    alert(data.message);
  });
}
