(function(){
  var header=document.getElementById('header'),burger=document.getElementById('burger');
  function onScroll(){header.classList.toggle('scrolled',window.scrollY>8)}
  window.addEventListener('scroll',onScroll,{passive:true});onScroll();
  if(burger)burger.addEventListener('click',function(){header.classList.toggle('open')});

  var io='IntersectionObserver' in window?new IntersectionObserver(function(es){
    es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})
  },{threshold:.12,rootMargin:'0px 0px -40px 0px'}):null;
  document.querySelectorAll('.rv').forEach(function(el){io?io.observe(el):el.classList.add('in')});

  var EMAIL='contato@conttechca.com.br';
  document.querySelectorAll('form[data-kind]').forEach(function(f){
    var c=f.querySelector('.consent'),b=f.querySelector('button[type=submit]');
    if(c)c.addEventListener('change',function(){b.disabled=!c.checked});
    f.addEventListener('submit',function(ev){
      ev.preventDefault();
      var d=new FormData(f),kind=f.dataset.kind,subj,lines=[];
      if(kind==='curriculo'){
        subj='Currículo - '+(d.get('area')||'')+' - '+(d.get('nome')||'');
        lines=['Nome: '+d.get('nome'),'Telefone: '+d.get('telefone'),'E-mail: '+d.get('email'),'Área: '+d.get('area'),'','(Currículo em PDF anexado)'];
      }else{
        subj=d.get('assunto')||'Contato pelo site';
        lines=['Nome: '+d.get('nome'),'Telefone: '+(d.get('telefone')||''),'E-mail: '+d.get('email'),'',d.get('mensagem')];
      }
      location.href='mailto:'+EMAIL+'?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(lines.join('\n'));
    });
  });
})();
