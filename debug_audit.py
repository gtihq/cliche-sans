import uharfbuzz as hb

blob = hb.Blob.from_file_path(r"C:\Users\Gio\Documents\Projetos\cliche-sans\dist\ClicheSans.ttf")
face = hb.Face(blob)
font = hb.Font(face)

TEXT = """Preciso falar do autoscale do LuckyMaker, porque a infra já tá de pé mas ainda não dá pra ligar, e eu fiz uma auditoria no código e nos secrets pra ver o que falta.
Isso é o primeiro bloqueio, e eu preciso de alguém do SRE pra criar o segredo, porque eu não crio segredo sem ok.
E isso a gente precisa tirar.
Precisa generalizar o job e a role pra qualquer tenant, e o boot tem que instalar e buscar tudo sozinho a partir da imagem base.
isso a gente precisa tirar do snapshot.
A role do Autoscaler só consegue passar, e a even7-lm-role nega a leitura, então o app cai no .env e não no Infisical, que não é o que a gente quer.
O job baixa o último backend.zip de 4 GB sem fixar a versão, então uma máquina que sobe no meio de um deploy pode pegar um build diferente das outras.
com mais de uma máquina algumas coisas quebram
então com 3 instâncias o report.csv sai parcial. A conciliação de pagamentos também lê log e WAL locais, e só enxerga o que passou pela máquina que ela roda.
Não existe /ready que devolva 503 durante o drain, então o Proxygon só descobre a saída por falha de conexão. Pior, o /health depende de Redis e MySQL, então se o Redis cair todas as instâncias ficam doentes ao mesmo tempo.
foi isso que estourou no teste de 18/12.
O líder do cron é gravado no Redis com TTL de 5 minutos e nunca é renovado, então se ele morrer de forma abrupta, que é o caso normal num scale-in, nenhum cron roda por até 5 minutos.
então duas máquinas atrás do mesmo NAT viram o mesmo nó (isso eu ainda preciso confirmar, vendo como as instâncias de tenant saem pra internet).
então ou corta request no meio ou fica pendurado.
IMO deveria ser avg by (app_id).
Também falta escrever a política de cada tenant, porque hoje só existe a do GDV.
O que eu sugiro de ordem
vale trocar por um perfil de leitura.
Tem também uma pendência que não é do autoscale, mas apareceu na auditoria. (editado)
Esse texto foi 100% escrito por IA e ele n~~ao pegou nada."""

buf = hb.Buffer()
buf.add_str(TEXT)
buf.guess_segment_properties()
hb.shape(font, buf, {"calt": True})
names = [font.glyph_to_string(gi.codepoint) for gi in buf.glyph_infos]
flags = [n for n in names if n.endswith(".flag")]
print("marcas:", len(flags))
print(" ".join(flags[:80]))
