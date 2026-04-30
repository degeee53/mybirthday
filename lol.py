import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Interactive Envelope", layout="centered")

st.title("Secret Message Envelope ✉️")
st.write("Draw a straight line across the envelope to cut it open!")

# We use a custom HTML/JS component because native Streamlit 
# doesn't support freehand drawing and "click anywhere" state toggles natively.
custom_html = """
<!DOCTYPE html>
<html>
<head>
<style>
  body {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 90vh;
    margin: 0;
    background-color: #f0f2f6;
    font-family: sans-serif;
    overflow: hidden;
  }
  
  #container {
    position: relative;
    width: 300px;
    height: 200px;
    cursor: crosshair;
  }

  /* The hidden message image */
  #message {
    position: absolute;
    bottom: 10px;
    left: 25px;
    width: 250px;
    height: auto;
    transition: transform 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    z-index: 1;
  }

  /* When the envelope is open, the message slides up */
  #container.open #message {
    transform: translateY(-180px);
  }

  /* The envelope body */
  #envelope-back {
    position: absolute;
    bottom: 0;
    width: 100%;
    height: 100%;
    background: #d4af37; /* Gold envelope */
    border-radius: 5px;
    z-index: 0;
  }

  #envelope-front {
    position: absolute;
    bottom: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(135deg, #e5c158 50%, #d4af37 50%);
    border-radius: 5px;
    z-index: 2;
    pointer-events: none; /* Let clicks pass through */
  }

  /* The drawing canvas for the cut line */
  #cut-canvas {
    position: absolute;
    top: 0;
    left: 0;
    z-index: 10;
  }

  /* Visual indication of the cut */
  .cut-line {
    position: absolute;
    top: 20px;
    width: 100%;
    height: 4px;
    background-color: transparent;
    z-index: 3;
    border-top: 2px dashed #444;
  }

  /* Hide canvas after cutting */
  #container.cut #cut-canvas {
    display: none;
  }
  
  /* Change cursor to pointer after cut */
  #container.cut {
    cursor: pointer;
  }
</style>
</head>
<body>

<div id="container">
  <div id="envelope-back"></div>
  
  <!-- Replace this src with your actual image URL -->
  <img id="message" src="https://picsum.photos/id/1025/250/300" alt="Secret Message">
  
  <div id="envelope-front">
    <div class="cut-line"></div>
  </div>
  
  <canvas id="cut-canvas" width="300" height="200"></canvas>
</div>

<script>
  const canvas = document.getElementById('cut-canvas');
  const ctx = canvas.getContext('2d');
  const container = document.getElementById('container');
  
  let isDrawing = false;
  let startX = 0;
  let isCut = false;

  // Set up canvas styles
  ctx.strokeStyle = '#ff4b4b'; // Streamlit red
  ctx.lineWidth = 4;
  ctx.lineCap = 'round';

  // Mouse events for drawing
  canvas.addEventListener('mousedown', (e) => {
    isDrawing = true;
    startX = e.offsetX;
    ctx.beginPath();
    ctx.moveTo(e.offsetX, e.clientY - canvas.getBoundingClientRect().top);
  });

  canvas.addEventListener('mousemove', (e) => {
    if (isDrawing) {
      ctx.clearRect(0, 0, canvas.width, canvas.height); // clear previous
      ctx.beginPath();
      ctx.moveTo(startX, 20); // fix Y to simulate a straight horizontal slice
      ctx.lineTo(e.offsetX, 20);
      ctx.stroke();
    }
  });

  canvas.addEventListener('mouseup', (e) => {
    isDrawing = false;
    let endX = e.offsetX;
    
    // Check if the cut was long enough (e.g., > 150px)
    if (Math.abs(endX - startX) > 150) {
      triggerCut();
    } else {
      // Clear if not long enough
      ctx.clearRect(0, 0, canvas.width, canvas.height);
    }
  });

  function triggerCut() {
    isCut = true;
    // Add classes to animate and hide canvas
    container.classList.add('cut');
    container.classList.add('open');
  }

  // Handle global clicks to toggle message after cut
  document.body.addEventListener('click', (e) => {
    if (isCut) {
      // Toggle the open state
      container.classList.toggle('open');
    }
  });
</script>

</body>
</html>
"""

# Render the HTML component
components.html(custom_html, height=500)
