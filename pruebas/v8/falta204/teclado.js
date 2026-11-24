(()=>{
  const real=window.visualViewport;
  class VV extends EventTarget{
    constructor(){super();this._h=null;this._s=1;this._o=0;this.onresize=null;this.onscroll=null}
    get height(){return this._h==null?window.innerHeight/this._s:this._h}
    get width(){return window.innerWidth/this._s}
    get offsetTop(){return this._o} get offsetLeft(){return 0} get pageTop(){return this._o+(window.scrollY||0)} get pageLeft(){return 0}
    get scale(){return this._s}
    dispatchEvent(e){const r=super.dispatchEvent(e);const f=this['on'+e.type];if(typeof f==='function')try{f.call(this,e)}catch(x){setTimeout(()=>{throw x})}return r}
  }
  const vv=new VV();
  try{Object.defineProperty(window,'visualViewport',{configurable:true,get:()=>vv})}catch(e){}
  // __teclado(px, off): abre un teclado de px (0 = lo cierra); con off, lo visible está corrido off px hacia abajo (offsetTop, como cuando
  // Safari de iOS corre lo visible al tocar un campo): alto innerHeight − px, y el teclado empieza en off + alto.
  // __zoom(s): acercar con dos dedos (el alto visible se divide entre s)
  window.__teclado=(px,off)=>{vv._s=1;vv._o=px>0?(off||0):0;vv._h=px>0?window.innerHeight-px:null;vv.dispatchEvent(new Event('resize'));if(off)vv.dispatchEvent(new Event('scroll'))};
  window.__zoom=s=>{vv._s=s;vv._o=0;vv._h=null;vv.dispatchEvent(new Event('resize'));vv.dispatchEvent(new Event('scroll'))};
  window.__vv_falso=()=>window.visualViewport===vv;
})();