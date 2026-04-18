import webview
import webbrowser
class Api:
    def open_creator(self):
        print("Launching Polytoria Creator...")
        webbrowser.open("polytoria://creator")
def run_launcher():
    api = Api()
    window = webview.create_window(
        'Polytoria Launcher', 
        'https://polytoria.com',
        js_api=api,
        width=1200,
        height=800
    )
    webview.start(lambda w: w.evaluate_js("""
        var btn = document.createElement("div");
        btn.innerHTML = "🛠️ OPEN CREATOR";
        btn.style.position = "fixed";
        btn.style.top = "80px";
        btn.style.left = "20px";
        btn.style.padding = "12px 20px";
        btn.style.background = "#3498db";
        btn.style.color = "white";
        btn.style.fontWeight = "bold";
        btn.style.borderRadius = "8px";
        btn.style.cursor = "pointer";
        btn.style.zIndex = "999999";
        btn.style.boxShadow = "0px 4px 10px rgba(0,0,0,0.3)";
        btn.onclick = function() {
            window.pywebview.api.open_creator();
        };
        document.body.appendChild(btn);
    """), window)
if __name__ == '__main__':
    run_launcher()
