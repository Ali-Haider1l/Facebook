(function () {
  "use strict";
  var statusEl=document.getElementById("status");
  var titles={home:["Welcome to Facebook","Your people, videos and communities — on the big screen.","https://www.facebook.com/"],watch:["Facebook Watch","Discover videos from creators and pages.","https://www.facebook.com/watch/"],reels:["Facebook Reels","Explore short videos and trends.","https://www.facebook.com/reels/"],friends:["Friends","Find people, see suggestions and friend requests.","https://www.facebook.com/friends/"],groups:["Groups","Visit the communities you follow.","https://www.facebook.com/groups/"],marketplace:["Marketplace","Explore listings and local marketplace activity.","https://www.facebook.com/marketplace/"],notifications:["Notifications","See updates from your Facebook account.","https://www.facebook.com/notifications/"],messenger:["Messenger","Open your conversations on Messenger.","https://www.messenger.com/"],pages:["Pages","Discover and manage Facebook Pages.","https://www.facebook.com/pages/"]};
  var page="home",nav=Array.prototype.slice.call(document.querySelectorAll(".nav-item"));
  function status(t){statusEl.textContent=t;}
  function openPage(key){var item=titles[key]||titles.home;status("Opening "+item[0]+" on the official Meta website…");window.location.href=item[2];}
  function setPage(key){page=key;var item=titles[key]||titles.home;document.getElementById("pageTitle").textContent=item[0];document.getElementById("pageSubtitle").textContent=item[1];nav.forEach(function(n){n.classList.toggle("active",n.getAttribute("data-page")===key);});status(item[0]+" selected · Press OK to open Facebook");}
  nav.forEach(function(n){n.addEventListener("click",function(){var key=n.getAttribute("data-page");setPage(key);openPage(key);});});
  Array.prototype.forEach.call(document.querySelectorAll("[data-open]"),function(b){b.addEventListener("click",function(){openPage(b.getAttribute("data-open"));});});
  function search(){var q=document.getElementById("searchInput").value.replace(/^\s+|\s+$/g,"");if(!q){status("Enter a name, page or topic to search.");document.getElementById("searchInput").focus();return;}window.location.href="https://www.facebook.com/search/top/?q="+encodeURIComponent(q);}
  document.getElementById("searchBtn").addEventListener("click",search);
  document.getElementById("searchInput").addEventListener("keydown",function(e){if(e.key==="Enter"||e.keyCode===13){e.preventDefault();search();}});
  document.getElementById("searchFocus").addEventListener("click",function(){document.getElementById("searchInput").focus();});
  document.getElementById("reloadBtn").addEventListener("click",function(){window.location.reload();});
  document.getElementById("loginBtn").addEventListener("click",function(){window.location.href="https://www.facebook.com/login/";});
  var modal=document.getElementById("aboutModal");
  function closeModal(){modal.hidden=true;document.getElementById("helpBtn").focus();}
  document.getElementById("helpBtn").addEventListener("click",function(){modal.hidden=false;document.getElementById("closeModal").focus();});
  document.getElementById("closeModal").addEventListener("click",closeModal);
  document.getElementById("modalOk").addEventListener("click",closeModal);
  document.addEventListener("keydown",function(e){
    var key=e.key,code=e.keyCode,active=document.activeElement;
    if(key==="Escape"||key==="Back"||key==="BrowserBack"||code===461||code===10009){if(!modal.hidden){closeModal();e.preventDefault();return;}if(active===document.getElementById("searchInput")){active.blur();e.preventDefault();return;}}
    if(modal.hidden&&(key==="ArrowDown"||key==="ArrowUp"||key==="ArrowLeft"||key==="ArrowRight")){
      var all=Array.prototype.slice.call(document.querySelectorAll("button:not([disabled]),input:not([disabled])")).filter(function(el){return el.offsetWidth||el.offsetHeight;});
      var i=all.indexOf(active);if(i<0)i=0;var next=i;
      if(key==="ArrowRight")next=Math.min(all.length-1,i+1);
      if(key==="ArrowLeft")next=Math.max(0,i-1);
      if(key==="ArrowDown")next=Math.min(all.length-1,i+3);
      if(key==="ArrowUp")next=Math.max(0,i-3);
      if(next!==i){e.preventDefault();all[next].focus();}
    }
  });
  window.addEventListener("load",function(){var first=document.querySelector(".nav-item.active");if(first)first.focus();});
}());