let cameraStream = null;
async function startCamera(){
  const video=document.getElementById('camera-video');
  if(!video) return;
  if(!navigator.mediaDevices?.getUserMedia){alert('Camera access is unavailable. Use localhost or HTTPS and a supported browser.');return;}
  try{cameraStream=await navigator.mediaDevices.getUserMedia({video:{facingMode:'user'},audio:false});video.srcObject=cameraStream;await video.play();}
  catch(err){alert('Could not start camera: '+err.message);}
}
function stopCamera(){
  if(cameraStream){cameraStream.getTracks().forEach(track=>track.stop());cameraStream=null;}
  const video=document.getElementById('camera-video');if(video)video.srcObject=null;
}
function captureBlob(){
  return new Promise((resolve,reject)=>{
    const video=document.getElementById('camera-video'),canvas=document.getElementById('camera-canvas');
    if(!video || !video.videoWidth){reject(new Error('Start the camera and wait for the preview first.'));return;}
    canvas.width=video.videoWidth;canvas.height=video.videoHeight;
    canvas.getContext('2d').drawImage(video,0,0);
    canvas.toBlob(blob=>blob?resolve(blob):reject(new Error('Could not capture image.')),'image/jpeg',0.9);
  });
}
document.getElementById('camera-start')?.addEventListener('click',startCamera);
document.getElementById('camera-stop')?.addEventListener('click',stopCamera);
window.addEventListener('pagehide',stopCamera);
