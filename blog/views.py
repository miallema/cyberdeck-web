from django.http import HttpResponse

def hello_world(request):
    return HttpResponse("""
        <body style="background: #000; color: #0f0; font-family: monospace; padding: 50px;">
            <h1>📟 CYBERDECK_NODE_01: ONLINE</h1>
            <p>Location: Lausanne, Switzerland</p>
            <p>Status: Ready for Green-Blue Deployment</p>
            <hr>
            <p>> _ Hello Michael. The foundation is solid.</p>
        </body>
    """)
