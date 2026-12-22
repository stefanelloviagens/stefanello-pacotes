fotos=[31378163,33191034,10876885,38250050,36659159,7037620,38178299,22885346,17709754,38250047]
tpl=open(__file__.replace('gen.py','tpl.html')).read()
for i,f in enumerate(fotos,1):
    url=f"https://images.pexels.com/photos/{f}/pexels-photo-{f}.jpeg?auto=compress&cs=tinysrgb&w=1600&h=2000&fit=crop"
    open(__file__.replace('gen.py',f'c{i}.html'),'w').write(tpl.replace('{{BG}}',url))
