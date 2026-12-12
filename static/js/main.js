function csrfToken(){return document.querySelector('meta[name="csrf-token"]')?.content || '';}
async function postForm(url, formData){
  return fetch(url,{method:'POST',body:formData,headers:{'X-CSRFToken':csrfToken()}});
}
