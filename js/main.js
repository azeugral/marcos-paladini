(function(){
  var d=document, root=d.documentElement;
  root.classList.add('js');
  var NUM='5532984164303';

  /* nav sólida ao rolar + gaveta */
  var nav=d.querySelector('.nav'), menu=d.querySelector('.nav-menu'), gav=d.getElementById('gaveta');
  function onScroll(){nav.classList.toggle('solida',scrollY>40)}
  addEventListener('scroll',onScroll,{passive:true});onScroll();
  function fecha(){gav.hidden=true;menu.setAttribute('aria-expanded','false')}
  menu.addEventListener('click',function(){var a=gav.hidden;gav.hidden=!a;menu.setAttribute('aria-expanded',String(a));if(a)nav.classList.add('solida');else onScroll()});
  gav.addEventListener('click',function(e){if(e.target.closest('a'))fecha()});

  /* fios: ligam cada folha dos autos ao quadro da foto */
  var palco=d.querySelector('.hero-palco'), svg=d.querySelector('.fios'), quadro=d.querySelector('.hero-quadro');
  var pares=[['.fo1','.f1','e'],['.fo2','.f2','d'],['.fo3','.f3','e'],['.fo4','.f4','d']];
  function fios(){
    if(getComputedStyle(svg).display==='none')return;
    var P=palco.getBoundingClientRect(), Q=quadro.getBoundingClientRect();
    svg.setAttribute('viewBox','0 0 '+P.width+' '+P.height);
    pares.forEach(function(p,i){
      var f=d.querySelector(p[0]), path=svg.querySelector(p[1]);
      var r=f.getBoundingClientRect();
      // posição sem o deslocamento da entrada
      var tx=new DOMMatrix(getComputedStyle(f).transform).m41||0;
      var esq=p[2]==='e';
      var x1=(esq?r.right:r.left)-tx-P.left, y1=r.top+r.height/2-P.top;
      var x2=(esq?Q.left:Q.right)-P.left+(esq?10:-10), y2=Q.top-P.top+Q.height*(i<2?.38:.62);
      var mx=(x1+x2)/2;
      var dd='M'+x1.toFixed(1)+' '+y1.toFixed(1)+' C'+mx.toFixed(1)+' '+y1.toFixed(1)+' '+mx.toFixed(1)+' '+y2.toFixed(1)+' '+x2.toFixed(1)+' '+y2.toFixed(1);
      path.setAttribute('d',dd);
      var L=Math.ceil(path.getTotalLength())+2; path.style.setProperty('--l',L);
    });
  }
  function inicia(){fios();requestAnimationFrame(function(){requestAnimationFrame(function(){d.querySelector('.hero').classList.add('pronto')})})}
  var hi=quadro.querySelector('img');
  if(d.fonts&&d.fonts.ready){Promise.all([d.fonts.ready,hi.decode?hi.decode().catch(function(){}):0]).then(inicia)}else inicia();
  setTimeout(function(){if(!d.querySelector('.hero.pronto'))inicia()},1200);
  var rt;addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(fios,80)});

  /* entrada ao rolar, simétrica: o centro entra primeiro */
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('vis');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
  d.querySelectorAll('.sobe').forEach(function(el){
    var r=el.getBoundingClientRect(), c=Math.abs((r.left+r.width/2)-innerWidth/2)/innerWidth;
    el.style.setProperty('--d',(Math.min(c,.5)*.4).toFixed(2)+'s');io.observe(el);
  });

  /* autos: cada trecho é grifado ao passar pelo meio da tela, e a nota da defesa acende */
  var notas={};d.querySelectorAll('.nota').forEach(function(n){notas[n.dataset.n]=n});
  var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');var n=notas[e.target.dataset.n];if(n)n.classList.add('on');io2.unobserve(e.target)}})},{rootMargin:'-30% 0px -40% 0px'});
  d.querySelectorAll('mark.g').forEach(function(m){io2.observe(m)});

  /* lightbox */
  var lb=d.getElementById('lb'), lbi=lb.querySelector('img'), lbc=lb.querySelector('figcaption'), ultimo=null;
  d.querySelectorAll('.ft').forEach(function(b){b.addEventListener('click',function(){
    ultimo=b;var im=b.querySelector('img');lbi.src=im.src;lbi.alt=im.alt;lbc.textContent=b.dataset.legenda||'';lb.hidden=false;d.body.style.overflow='hidden';lb.querySelector('.lb-x').focus();
  })});
  function fechaLb(){lb.hidden=true;d.body.style.overflow='';if(ultimo)ultimo.focus()}
  lb.addEventListener('click',function(e){if(e.target===lb||e.target.closest('.lb-x'))fechaLb()});
  addEventListener('keydown',function(e){if(e.key==='Escape'){if(!lb.hidden)fechaLb();if(!gav.hidden)fecha()}});

  /* formulário → WhatsApp */
  var form=d.getElementById('form');
  form.addEventListener('submit',function(e){
    e.preventDefault();
    var f=form.elements, nome=f.nome.value.trim(), erro=form.querySelector('.erro');
    if(!nome){erro.hidden=false;f.nome.focus();return}
    erro.hidden=true;
    var quem=(form.querySelector('[name=quem]:checked')||{}).value||'mim';
    var sit=(form.querySelector('[name=sit]:checked')||{}).value;
    var linhas=['Olá, Dr. Marcos! Sou *'+nome+'* e preciso de orientação da defesa.',''];
    linhas.push('*Defesa para:* '+quem);
    if(sit)linhas.push('*Situação:* '+sit);
    if(f.cidade.value.trim())linhas.push('*Cidade/comarca:* '+f.cidade.value.trim());
    linhas.push('*Urgência:* '+f.urg.value);
    if(f.txt.value.trim())linhas.push('','*O que aconteceu:* '+f.txt.value.trim());
    linhas.push('','(mensagem enviada pelo site)');
    window.open('https://wa.me/'+NUM+'?text='+encodeURIComponent(linhas.join('\n')),'_blank','noopener');
  });
  form.elements.nome.addEventListener('input',function(){form.querySelector('.erro').hidden=true});
})();
