"""Google Analytics 4 con consentimiento previo (LSSI art. 22.2 y guía de cookies de la AEPD).

- Sin GA4_ID no se genera nada: ni banner ni script.
- GA4 solo se carga cuando el visitante pulsa «Aceptar». «Rechazar» es igual de visible.
- El banner no es modal: no tapa el contenido ni bloquea enlaces o botones, y está oculto
  en el HTML (atributo hidden). Lo muestra el script, así que robots e IA que leen el HTML
  ven la página entera y pueden seguir todos los enlaces.
- Evento «clic_amazon» (asin, producto, ubicacion, pagina) en cada clic hacia Amazon.
- Evento «clic_test» (con «ubicacion» y «pagina») en cada clic hacia el simulador, solo con consentimiento.
- La elección se guarda 12 meses en localStorage (almacenamiento técnico, exento) y se puede
  cambiar con el enlace «Configurar cookies» del pie.
"""
import re

PLANTILLA = """<div class="aviso-cookies" id="aviso-cookies" role="region" aria-label="Aviso de cookies" hidden>
<p>Usamos cookies de Google Analytics para contar las visitas y saber qué páginas son útiles. Solo se activan si aceptas. <a href="/cookies/">Más información</a></p>
<div class="aviso-cookies-botones"><button type="button" data-c="no">Rechazar</button><button type="button" data-c="si">Aceptar</button></div>
</div>
<script>
(function(){var ID="__ID__",K="md_cookies",DIAS=365,b=document.getElementById("aviso-cookies");if(!b)return;
function cargar(){if(window.gtag)return;window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag("js",new Date());gtag("config",ID);var s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id="+ID;document.head.appendChild(s);
document.addEventListener("click",function(e){var z=e.target.closest&&e.target.closest('a[href*="amazon.es/"]');if(!z)return;
var m=z.href.match(/\\/dp\\/([A-Z0-9]{10})/),f=z.closest("article.ficha,.ficha"),t=f&&f.querySelector("h3");
var w=z.closest(".cta-heroe,.heroe")?"cabecera":z.closest("table")?"tabla":f?"ficha":z.closest(".resultado,[id^='r-']")?"simulador":"texto";
gtag("event","clic_amazon",{asin:m?m[1]:"busqueda",producto:(t?t.textContent:z.textContent).trim().slice(0,80),ubicacion:w,pagina:location.pathname})});
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest('a[href^="/simulador-dashcam/"]');if(!a||location.pathname.indexOf("/simulador-dashcam/")===0)return;
var u=a.classList.contains("barra-test")?"barra_movil":a.classList.contains("banda-test")?"banda":a.classList.contains("menu-test")?"menu":a.closest(".heroe")?"cabecera":a.closest("footer")?"pie":"texto";
gtag("event","clic_test",{ubicacion:u,pagina:location.pathname})})}
function borrar(){document.cookie.split(";").forEach(function(c){var n=c.split("=")[0].trim();if(n.indexOf("_ga")===0){["",location.hostname,"."+location.hostname.replace(/^www\\./,"")].forEach(function(d){document.cookie=n+"=; Max-Age=0; path=/"+(d?"; domain="+d:"")})}})}
var v=null;try{v=JSON.parse(localStorage.getItem(K))}catch(e){}
if(v&&v.t&&(Date.now()-v.t)<DIAS*864e5){if(v.c==="si")cargar()}else{b.hidden=false}
b.addEventListener("click",function(e){var c=e.target.getAttribute("data-c");if(!c)return;try{localStorage.setItem(K,JSON.stringify({c:c,t:Date.now()}))}catch(x){}b.hidden=true;if(c==="si"){cargar()}else{var habia=!!window.gtag;borrar();if(habia)location.reload()}});
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("[data-ajustes-cookies]");if(a){e.preventDefault();b.hidden=false;b.querySelector("button").focus()}});
})();
</script>"""


def banner(ga4_id):
    if not ga4_id:
        return ""
    if not re.fullmatch(r"G-[A-Z0-9]{4,20}", ga4_id):
        raise SystemExit(f"GA4_ID no válido: {ga4_id!r} (formato esperado G-XXXXXXXXXX)")
    return PLANTILLA.replace("__ID__", ga4_id)


def enlace_pie(ga4_id):
    return ' · <a href="/cookies/#ajustes" data-ajustes-cookies>Configurar cookies</a>' if ga4_id else ""


def politica(txt, ga4_id):
    """Deja en la política de cookies (y de privacidad) la versión con o sin Google Analytics."""
    quitar, dejar = ("SIN_GA4", "CON_GA4") if ga4_id else ("CON_GA4", "SIN_GA4")
    txt = re.sub(rf"<!--{quitar}-->.*?<!--/{quitar}-->", "", txt, flags=re.S)
    return txt.replace(f"<!--{dejar}-->", "").replace(f"<!--/{dejar}-->", "")
