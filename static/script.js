// On page load, call backend API
fetch('/api/hello')
  .then(res => res.json())
  .then(data => {
    document.getElementById('response').innerText = data.message;
  })
  .catch(err => {
    document.getElementById('response').innerText = "Backend not reachable ❌";
  });

// Handle feedback form
document.getElementById('feedbackForm').addEventListener('submit', function(e) {
  e.preventDefault();

  const name = document.getElementById('name').value;
  const message = document.getElementById('message').value;

  fetch('/api/feedback', {
    method: 'POST',
    headers: {'Content-Type': 'application/x-www-form-urlencoded'},
    body: `name=${encodeURIComponent(name)}&message=${encodeURIComponent(message)}`
  })
    .then(res => res.json())
    .then(data => {
      document.getElementById('result').innerText = data.message;
    });
});
