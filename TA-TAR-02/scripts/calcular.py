import csv, statistics, collections, pathlib, math
D=pathlib.Path(__file__).resolve().parents[1]/'datos'
def read(n):
 with (D/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(n,h,r):
 with (D/n).open('w',encoding='utf-8',newline='') as f:w=csv.writer(f);w.writerow(h);w.writerows(r)
def ranks(v):
 return [1+sum(y>x for y in v)+(sum(y==x for y in v)-1)/2 for x in v]
r=read('requisitos.csv'); ids=[x['id'] for x in r]; e=sum(int(x['esfuerzo']) for x in r); m=sum(int(x['esfuerzo']) for x in r if x['categoria_provisional']=='M');print(f'Must: {m}/{e} = {100*m/e:.2f}%');assert m/e<=.6
k=read('respuestas_kano.csv'); v=read('votaciones.csv'); kids={x['id'] for x in read('caracteristicas_kano.csv')}
if not k: raise SystemExit('Pendiente: introducir respuestas Kano.')
mat=['QAAAO','RIIIM','RIIIM','RIIIM','RRRRQ']; participants={x['participante'] for x in k}; pairs={(x['participante'],x['id']) for x in k};assert len(participants)>=5 and len(pairs)==len(k) and pairs=={(a,b) for a in participants for b in kids}
counts={i:collections.Counter() for i in kids}
for x in k:
 a,b=int(x['funcional']),int(x['disfuncional']);assert 1<=a<=5 and 1<=b<=5;counts[x['id']][mat[a-1][b-1]]+=1
out=[]
for i in sorted(kids):
 c=counts[i]; top=max(c.values());out.append([i,*[c[j] for j in 'MOAIRQ'],'/'.join(j for j in 'MOAIRQ' if c[j]==top)])
write('resultados_kano.csv',['id',*'MOAIRQ','moda_o_empate'],out)
# Votación ponderada: solo las votaciones válidas (100 puntos exactos).
# Los registros originales e inválidos se conservan aparte y no se usan.
ctrl=read('control_votaciones_16dic.csv'); orig={x['registro']:x for x in read('votaciones_originales_16dic.csv')}
validos=[x for x in ctrl if x['estado']=='valida']
for x in ctrl:
 suma=sum(int(orig[x['registro']][i]) for i in ids); assert suma==int(x['suma']) and (suma==100)==(x['estado']=='valida'),x
assert [x['participante'] for x in v]==[x['participante'] for x in validos],'votaciones.csv no coincide con los registros válidos'
for x,c in zip(v,validos):
 vals=[int(x[i]) for i in ids]; assert min(vals)>=0 and sum(vals)==100 and vals==[int(orig[c['registro']][i]) for i in ids],x['participante']
puntos=[sum(int(x[i]) for x in v) for i in ids]; assert sum(puntos)==100*len(v)
rv=ranks(puntos); orden=sorted(range(len(ids)),key=lambda j:(rv[j],j))
# Spearman: rangos promedio en empates (M>S>C>W; más puntos = rango 1) y
# correlación de Pearson entre ambos rangos.
rm=ranks([{'M':4,'S':3,'C':2,'W':1}[x['categoria_provisional']] for x in r])
rho=statistics.correlation(rm,rv)
# Comprobación con la fórmula de Pearson escrita explícitamente.
n=len(ids); mm=sum(rm)/n; mv=sum(rv)/n
rho2=sum((a-mm)*(b-mv) for a,b in zip(rm,rv))/math.sqrt(sum((a-mm)**2 for a in rm)*sum((b-mv)**2 for b in rv))
assert abs(rho-rho2)<1e-12
num=lambda z:f'{z:g}'.replace('.',',')
write('resultados_votacion.csv',['id','moscow','puntos','rango_moscow','rango_votacion'],[[ids[j],r[j]['categoria_provisional'],puntos[j],rm[j],rv[j]] for j in orden])
write('coeficiente_spearman.csv',['n','rho'],[[n,f'{rho:.6f}']])
with (D/'resultados_votacion.tex').open('w',encoding='utf-8') as f:
 for j in orden: f.write(f'{ids[j]} & {r[j]["categoria_provisional"]} & {puntos[j]} & {num(rm[j])} & {num(rv[j])} '+chr(92)*2+'\n')
with (D/'coeficiente_spearman.tex').open('w',encoding='utf-8') as f: f.write(f'{rho:.4f}'.replace('.','{,}'))
print(f'Spearman (n={n}): {rho:.6f}')
print('Votaciones válidas:',', '.join(x['participante'] for x in v),'| puntos totales:',sum(puntos))
# Alcance de la primera versión según las decisiones del estudiante (alcance_v1.csv).
# Se conserva la categoría MoSCoW original para mantener la trazabilidad.
alc={x['id']:x['decision'] for x in read('alcance_v1.csv')}
assert sorted(alc)==sorted(ids) and set(alc.values())<={'incluido','aplazado','pendiente'}
assert all(alc[x['id']]=='incluido' for x in r if x['categoria_provisional']=='M'),'Todo Must debe estar incluido'
etiqueta={'incluido':'Incluido','aplazado':'Aplazado','pendiente':'Pendiente de decisión'}
esf={x['id']:int(x['esfuerzo']) for x in r}; kano={x[0]:x[-1] for x in out}
suma={d:sum(esf[i] for i in ids if alc[i]==d) for d in etiqueta}; assert sum(suma.values())==e
pct=lambda z:f'{100*z/e:.2f}'.replace('.',',')
usados=[d for d in etiqueta if d in alc.values()]  # solo los grupos con requisitos
with (D/'alcance_v1.tex').open('w',encoding='utf-8') as f:
 for d in usados:
  for j,i in enumerate(ids):
   if alc[i]==d: f.write(f'{i} & {r[j]["categoria_provisional"]} & {kano.get(i,"--")} & {num(rv[j])} & {esf[i]} & {etiqueta[d]} '+chr(92)*2+'\n')
  f.write(chr(92)+'midrule\n')
 B=chr(92)
 for d in usados: f.write(f'{B}multicolumn{{4}}{{l}}{{Esfuerzo {etiqueta[d].lower()}}} & {suma[d]} & {pct(suma[d])}{B},{B}% '+B*2+'\n')
print('Alcance v1:',', '.join(f'{d} {sum(alc[i]==d for i in ids)} requisitos, esfuerzo {suma[d]}/{e} = {pct(suma[d])} %' for d in usados))
