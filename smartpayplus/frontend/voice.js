function startVoice() {
  const recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
  recognition.lang = "en-IN";
  recognition.start();

  recognition.onresult = function(event) {
    const command = event.results[0][0].transcript.toLowerCase();
    if (command.includes("pay")) {
      alert("Say the merchant and amount to continue the payment.");
    } else if (command.includes("travel")) {
      alert("Opening travel planner...");
      document.getElementById("travel-list").scrollIntoView();
    }
  };
}
