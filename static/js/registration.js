document.getElementById('capture-register')?.addEventListener('click',async()=>{
 const status=document.getElementById('register-status');
 try{
  const form=document.getElementById('register-form');
  if(!form.reportValidity()) return;
  if(!document.getElementById('consent').checked){status.textContent='Consent is required.';return;}
  const blob=await captureBlob(),data=new FormData(form);
  data.append('consent','yes');data.append('image',blob,'capture.jpg');
  status.textContent='Processing face sample…';
  const response=await postForm('/api/register',data),result=await response.json();
  status.textContent=result.message||result.error;
  if(result.ok) form.reset();
 }catch(err){status.textContent=err.message;}
});
