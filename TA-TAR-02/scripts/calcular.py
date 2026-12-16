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
from fractions import Fraction
raw=read('votaciones_originales.csv')
assert len({x['participante'] for x in raw})==len(raw)
normalized=[]; shown=[]; control=[]
for x in raw:
 vals=[int(x[i]) for i in ids]; total=sum(vals); assert total>0 and min(vals)>=0
 exact=[Fraction(100*z,total) for z in vals]; normalized.append(exact)
 cents=[int(z*100) for z in exact]
 for j in sorted(range(len(ids)),key=lambda j: (-(exact[j]*100-cents[j]),j))[:10000-sum(cents)]: cents[j]+=1
 assert sum(cents)==10000
 shown.append([x['participante'],*[f'{z/100:.2f}' for z in cents]])
 control.append([x['participante'],total,'original válida' if total==100 else 'normalizada; original inválida'])
write('votaciones_normalizadas.csv',['participante',*ids],shown)
write('control_normalizacion.csv',['participante','total_original','estado'],control)
points=[sum(x[j] for x in normalized) for j in range(len(ids))]; a=ranks([{'M':4,'S':3,'C':2,'W':1}[x['categoria_provisional']] for x in r]);b=ranks(points)
rho=statistics.correlation(a,b)
write('resultados_votacion_exploratoria.csv',['id','puntos_normalizados','rango'],[[i,f'{float(p):.6f}',q] for i,p,q in sorted(zip(ids,points,b),key=lambda x:x[2])])
write('spearman_exploratorio.csv',['id','rango_moscow','rango_votacion'],zip(ids,a,b));write('coeficiente_exploratorio.csv',['rho'],[[rho]])
print('Spearman exploratorio:',rho)
with (D/'resultados_normalizados.tex').open('w',encoding='utf8') as f:
 for i,p,q in sorted(zip(ids,points,b),key=lambda x:x[2]):
  j=ids.index(i);f.write(f'{i} & {r[j]["categoria_provisional"]} & {float(p):.4f} & {a[j]:g} & {q:g} '+chr(92)*2+'\n')
