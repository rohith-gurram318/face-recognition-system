document.getElementById('recognize-now')?.addEventListener('click',async()=>{
 const name=document.getElementById('match-name'),detail=document.getElementById('match-detail');
 try{
  const blob=await captureBlob(),data=new FormData();data.append('image',blob,'capture.jpg');
  name.textContent='Checking…';detail.textContent='Processing locally on this computer.';
  const response=await postForm('/api/recognize',data),result=await response.json();
  if(!result.ok) throw new Error(result.error||'Recognition failed.');
  name.textContent=result.match;
  detail.textContent=result.distance==null?(result.message||'No reliable match.'):`Distance: ${Number(result.distance).toFixed(1)} · Attendance: ${result.attendance||'not recorded'}`;
 }catch(err){name.textContent='Unable to recognize';detail.textContent=err.message;}
});
