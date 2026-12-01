"""Le Chemin des Rois - campagne didacticielle (Python pur, sans Kivy).

Quatre chapitres, un par peuple, trois missions chacun. Chaque mission enseigne une partie du jeu et fait avancer une
histoire commune : celle de la Cartouche, relique qui garde la memoire du monde du jeu, portee tour a tour par quatre
peuples au fil des grandes ères de l'histoire du jeu video.
"""
import corridor as C

# --------------------------------------------------------------------------- personnages
SPEAKERS = {
    'Archiviste': 'i_book',
    'Aurèle': 'em_kingdom',
    'Gorak': 'em_horde',
    'Ysalen': 'em_nightelf',
    'Morwen': 'em_undead',
    'Conseil': 'i_star',
}

CHAPTERS = [
    dict(id=1, title="L'Étincelle", era='1958 - 1983', fac='kingdom',
         blurb="Le royaume d'Aurèle naît d'un point de lumière et traverse l'âge d'or des salles d'arcade, jusqu'au Grand Krach.",
         teach='Déplacer, frapper, produire, donner des ordres'),
    dict(id=2, title='Les Guerres des consoles', era='1985 - 1994', fac='horde',
         blurb='La Horde de Gorak, née des ruines du Krach, apprend la magie et la progression des héros.',
         teach='Sorts, niveaux, sort ultime'),
    dict(id=3, title='Le Troisième Axe', era='1996 - 2004', fac='nightelf',
         blurb="Les Elfes de la nuit découvrent la profondeur : le monde passe en trois dimensions, puis en ligne.",
         teach='Profondeur, camps neutres, objets, boutique'),
    dict(id=4, title='Les Serveurs oubliés', era='2008 - aujourd\'hui', fac='undead',
         blurb="Les Morts-vivants sont les jeux abandonnés : ils reviennent pour défendre la Cartouche contre l'Oubli.",
         teach='Défense, composition de l\'armée, alliés'),
]

# --------------------------------------------------------------------------- missions
# Objectifs ('k') : move, kills, produce (kind), cast, learn, spells, ultlearn, level, ult, depth, camps, buy (key), use, stance, survive, base
# Actions ('do') : ('wave', equipe, [types]) ; ('every', periode_s, equipe, [types]) ; ('ai_on',) ; ('stance1', nom) ; ('gold', n)


def G(k, text, n=1, **kw):
    d = dict(k=k, text=text, n=n)
    d.update(kw)
    return d


MISSIONS = [
    # ------------------------------------------------------------------ Chapitre 1 : le Royaume
    dict(id='1.1', chapter=1, title='Le premier point', year='1958', fac='kingdom', hero=0, enemy='horde', diff=0, ehero=0,
         gold=100, camps=False, ai_on=False, teach="Déplacer le héros et attaquer",
         intro=[("Archiviste", "Avant les royaumes, il y eut une étincelle. En 1958, dans un laboratoire, deux joueurs se renvoyèrent un point lumineux au-dessus d'un filet tracé sur un écran. Le monde du jeu venait de naître."),
                ("Archiviste", "Ce monde garde sa mémoire dans une relique : la Cartouche. Quatre peuples la porteront tour à tour. Voici leur histoire, et la vôtre."),
                ("Aurèle", "Je suis Aurèle, gardienne du premier royaume. Une étincelle ne suffit pas : il faut apprendre à bouger et à frapper.")],
         steps=[
             dict(say=[("Conseil", "Posez le pouce sur la zone en bas à gauche et glissez-le : votre héros avance.")],
                  goals=[G('move', 'Déplacez votre héros de 400 pas', 400)],
                  after=[("Aurèle", "Bien. Un royaume qui ne bouge pas ne survit pas.")]),
             dict(say=[("Aurèle", "Des Ombres approchent. Elles rôdent autour des jeux qu'on oublie."),
                       ("Conseil", "Approchez-vous d'un ennemi : votre héros frappe tout seul à l'arrêt. Le bouton rouge ATTAQUE le fait frapper en marchant.")],
                  do=[('wave', 1, ['soldier'] * 3)],
                  goals=[G('kills', 'Battez 3 ennemis', 3)],
                  after=[("Aurèle", "Les premières Ombres reculent. La Cartouche est en sécurité... pour l'instant.")]),
         ],
         outro=[("Archiviste", "Premier point marqué. Mais un royaume ne tient pas avec un seul héros.")]),

    dict(id='1.2', chapter=1, title="La salle d'arcade", year='1978', fac='kingdom', hero=0, enemy='horde', diff=0, ehero=0,
         gold=330, camps=False, ai_on=False, teach="Produire des unités",
         intro=[("Archiviste", "1978. Les salles d'arcade s'illuminent, et les foules accourent. Le royaume voit grand : il lui faut une armée.")],
         steps=[
             dict(say=[("Conseil", "Touchez les cartes en haut de l'écran pour produire des unités. Un appui long en produit 5 d'un coup. Le chiffre est leur coût en or.")],
                  goals=[G('produce', 'Produisez 6 unités', 6)],
                  after=[("Aurèle", "Plus on est nombreux, plus l'écran est lumineux !")]),
             dict(say=[("Aurèle", "Une vague d'Ombres arrive. Que votre armée m'accompagne.")],
                  do=[('wave', 1, ['soldier'] * 4 + ['archer'] * 2)],
                  goals=[G('kills', 'Repoussez la vague (6 ennemis)', 6)],
                  after=[("Conseil", "L'attitude « Suivre » garde vos troupes autour du héros : corps à corps devant, tireurs derrière.")]),
         ],
         outro=[("Archiviste", "Les salles d'arcade brillaient de mille feux. Personne ne voyait venir l'orage.")]),

    dict(id='1.3', chapter=1, title='Le Grand Krach', year='1983', fac='kingdom', hero=0, enemy='horde', diff=0, ehero=0,
         gold=330, camps=False, ai_on=False, ebase=3200, teach="Donner des ordres à l'armée (attitudes)",
         intro=[("Archiviste", "1983. Trop de jeux, trop vite : le Grand Krach assombrit les salles. Les Ombres attaquent la Cartouche en force.")],
         steps=[
             dict(say=[("Conseil", "Les boutons du bas donnent un ordre à toute l'armée. Choisissez « Tenir » : elle reste près de la base pour la défendre.")],
                  goals=[G('stance', 'Donnez l\'ordre « Tenir »', stance='hold')],
                  after=[("Aurèle", "Tenons la ligne !")]),
             dict(say=[("Aurèle", "Ils arrivent !")],
                  do=[('wave', 1, ['soldier'] * 5 + ['archer'] * 3)],
                  goals=[G('kills', 'Défendez la base (8 ennemis)', 8)],
                  after=[("Aurèle", "Le Krach recule. Passons à l'attaque.")]),
             dict(say=[("Conseil", "« Avancer » lance toute l'armée à l'assaut. Détruisez la base ennemie.")],
                  do=[('ai_on',)],
                  goals=[G('stance', 'Donnez l\'ordre « Avancer »', stance='advance'), G('base', 'Détruisez la base ennemie')],
                  after=[]),
         ],
         outro=[("Aurèle", "Le Krach n'a pas eu raison d'Aurèle. Mais la Cartouche a changé de mains : la Horde de Gorak, née des ruines, la réclame."),
                ("Archiviste", "Chapitre suivant : les guerres des consoles.")]),

    # ------------------------------------------------------------------ Chapitre 2 : la Horde
    dict(id='2.1', chapter=2, title='Du sang neuf', year='1985', fac='horde', hero=0, enemy='kingdom', diff=0, ehero=0,
         gold=260, camps=False, ai_on=False, teach="Apprendre et lancer des sorts",
         intro=[("Archiviste", "1985. Des cendres du Krach renaît l'industrie du jeu. La Horde de Gorak, née des rejetés, veut sa place."),
                ("Gorak", "Nous n'avons ni couronne ni salle d'arcade. Nous avons des sorts, et la rage.")],
         steps=[
             dict(say=[("Conseil", "Vous avez 1 point de compétence. Touchez le + doré sur un sort pour l'apprendre.")],
                  goals=[G('learn', 'Apprenez un sort', 1)],
                  after=[("Gorak", "Un sort appris ne s'oublie plus.")]),
             dict(say=[("Conseil", "Touchez le cercle du sort pour le lancer. Le chiffre indique le temps avant de pouvoir le relancer.")],
                  goals=[G('cast', 'Lancez vos sorts 3 fois', 3)],
                  after=[("Gorak", "Voyons-le sur des ennemis !")]),
             dict(say=[("Gorak", "Les gardes du vieux royaume arrivent.")],
                  do=[('wave', 1, ['soldier'] * 4 + ['archer'] * 2)],
                  goals=[G('kills', 'Battez 6 ennemis avec vos sorts', 6)],
                  after=[("Gorak", "Un sort bien placé vaut dix lames.")]),
         ],
         outro=[("Archiviste", "La magie des consoles ne faisait que commencer.")]),

    dict(id='2.2', chapter=2, title='Niveau supérieur', year='1989', fac='horde', hero=0, enemy='kingdom', diff=0, ehero=0,
         gold=260, camps=False, ai_on=False, hero_level=2, xp=2.5, teach="Progresser de niveau",
         intro=[("Archiviste", "1989. Les consoles seize bits arrivent : les héros gagnent des niveaux, et chaque victoire les rend plus forts.")],
         steps=[
             dict(say=[("Gorak", "Chaque ennemi tombé près de moi m'apprend quelque chose. Battez-vous !"),
                       ("Conseil", "La barre bleue sous la vie du héros est son expérience. À chaque niveau : 1 point de compétence.")],
                  do=[('every', 30, 1, ['soldier'] * 5 + ['archer'] * 3), ('wave', 1, ['soldier'] * 5 + ['archer'] * 3)],
                  goals=[G('level', 'Atteignez le niveau 4', 4)],
                  after=[("Gorak", "Je me sens plus fort. Dépensons ces points !")]),
             dict(say=[("Conseil", "Un sort monte de niveau pour 1 point : niveau 2 dès le niveau de héros 3, niveau 3 dès le niveau 5.")],
                  goals=[G('spells', 'Ayez 3 niveaux de sorts en tout', 3)],
                  after=[("Gorak", "Un héros qui progresse, voilà notre arme secrète.")]),
         ],
         outro=[("Archiviste", "Les jeux de rôle faisaient de chaque joueur un héros.")]),

    dict(id='2.3', chapter=2, title='Le tournoi des seize bits', year='1994', fac='horde', hero=0, enemy='kingdom', diff=0, ehero=0,
         gold=420, camps=False, ai_on=False, hero_level=4, xp=2.5, teach="Sort ultime et assaut final",
         intro=[("Archiviste", "1994. Le grand tournoi des consoles : la Horde défie la vieille garde du royaume, maîtresse de la Cartouche.")],
         steps=[
             dict(say=[("Gorak", "Montons en puissance avant l'assaut.")],
                  do=[('every', 28, 1, ['soldier'] * 5 + ['archer'] * 3), ('wave', 1, ['soldier'] * 5 + ['archer'] * 3)],
                  goals=[G('level', 'Atteignez le niveau 6', 6)],
                  after=[("Conseil", "Au niveau 6, le sort ultime se débloque : touchez son + doré, puis son cercle isolé.")]),
             dict(say=[],
                  goals=[G('ultlearn', 'Apprenez le sort ultime (cercle isolé)')],
                  after=[]),
             dict(say=[("Gorak", "Lâchons la Fureur !")],
                  goals=[G('ult', 'Lancez votre sort ultime')],
                  after=[("Gorak", "À l'assaut du vieux royaume !")]),
             dict(say=[("Conseil", "Donnez l'ordre « Avancer » et détruisez la base ennemie.")],
                  do=[('ai_on',), ('stance1', 'hold')],
                  goals=[G('base', 'Détruisez la base ennemie')],
                  after=[]),
         ],
         outro=[("Gorak", "Le vieux royaume plie. Mais une troisième voie s'ouvre, loin de nos plaines : la profondeur."),
                ("Archiviste", "Chapitre suivant : le troisième axe.")]),

    # ------------------------------------------------------------------ Chapitre 3 : les Elfes de la nuit
    dict(id='3.1', chapter=3, title='Une nouvelle dimension', year='1996', fac='nightelf', hero=2, enemy='undead', diff=0, ehero=0,
         gold=200, camps=True, ai_on=False, hero_level=2, teach="Se déplacer en profondeur et vaincre un camp",
         intro=[("Archiviste", "1996. Le monde du jeu prend de la profondeur : on peut enfin monter, descendre, contourner."),
                ("Ysalen", "Les Elfes de la nuit voient ce que les autres ne voient pas : le troisième axe.")],
         steps=[
             dict(say=[("Conseil", "Poussez la manette vers le haut : le héros monte vers le bord haut du terrain.")],
                  goals=[G('depth', 'Montez jusqu\'au bord haut du terrain', 3.0)],
                  after=[("Ysalen", "Voilà notre domaine : les créatures qui gardent les trésors.")]),
             dict(say=[("Conseil", "Le camp de loups près de votre base se réveille quand vous approchez. Votre héros les affronte ; frappez et lancez vos sorts.")],
                  goals=[G('camps', 'Vainquez un camp de créatures', 1)],
                  after=[("Ysalen", "Les créatures laissent de l'or, de l'expérience... et parfois un objet.")]),
         ],
         outro=[("Archiviste", "La profondeur cachait bien des richesses.")]),

    dict(id='3.2', chapter=3, title='Le butin', year='1998', fac='nightelf', hero=2, enemy='undead', diff=0, ehero=0,
         gold=320, camps=True, ai_on=False, hero_level=3, teach="Boutique et objets",
         intro=[("Archiviste", "1998. Les mondes persistants naissent, et avec eux la quête du butin.")],
         steps=[
             dict(say=[("Conseil", "Près de votre base, le bouton Boutique apparaît. Achetez une Potion de soin (70 or).")],
                  goals=[G('buy', 'Achetez une Potion de soin', 1, key='potion')],
                  after=[("Ysalen", "Elle est dans votre sac, en haut de l'écran.")]),
             dict(say=[("Conseil", "Touchez l'objet à bord vert en haut de l'écran pour l'utiliser.")],
                  goals=[G('use', 'Utilisez votre potion', 1)],
                  after=[("Ysalen", "Maintenant, allons chercher plus de butin.")]),
             dict(say=[("Conseil", "Vainquez deux camps : ils rapportent des objets que vous gardez.")],
                  goals=[G('camps', 'Vainquez 2 camps', 2)],
                  after=[("Ysalen", "Le butin des anciens mondes est à nous.")]),
         ],
         outro=[("Archiviste", "Chaque coffre ouvert était une petite victoire.")]),

    dict(id='3.3', chapter=3, title='Le grand raid', year='2004', fac='nightelf', hero=2, enemy='undead', diff=0, ehero=0,
         gold=420, camps=True, ai_on=False, hero_level=4, teach="Combiner armée, camps et assaut",
         intro=[("Archiviste", "2004. Les mondes en ligne rassemblent des milliers de joueurs : on part en raid avec toute son armée.")],
         steps=[
             dict(say=[("Conseil", "Choisissez l'ordre « Suivre » : votre armée accompagne le héros et l'aide contre les créatures.")],
                  goals=[G('stance', 'Donnez l\'ordre « Suivre »', stance='follow')],
                  after=[]),
             dict(say=[("Ysalen", "Un raid se prépare. Produisez des troupes puis nettoyez deux camps.")],
                  goals=[G('produce', 'Produisez 5 unités', 5), G('camps', 'Vainquez 2 camps', 2)],
                  after=[("Ysalen", "Les mondes en ligne connaissent la gloire. Écrasons les Morts-vivants !")]),
             dict(say=[("Conseil", "Détruisez la base ennemie.")],
                  do=[('ai_on',)],
                  goals=[G('base', 'Détruisez la base ennemie')],
                  after=[]),
         ],
         outro=[("Ysalen", "La gloire des mondes en ligne ne dura qu'un temps. Les serveurs s'éteignent un à un."),
                ("Archiviste", "Chapitre suivant : les serveurs oubliés.")]),

    # ------------------------------------------------------------------ Chapitre 4 : les Morts-vivants
    dict(id='4.1', chapter=4, title='La relève', year='2008', fac='undead', hero=0, enemy='kingdom', diff=0, ehero=0,
         gold=300, camps=False, ai_on=False, teach="Composer son armée et défendre",
         intro=[("Archiviste", "2008. Les téléphones remplacent les consoles. Ce que l'on oublie revient hanter le monde : voici les Morts-vivants."),
                ("Morwen", "Nous sommes les jeux abandonnés. On nous croyait morts ; nous veillons sur la Cartouche.")],
         steps=[
             dict(say=[("Conseil", "Les archers (tireurs) battent les fantassins. Produisez 3 archers.")],
                  goals=[G('produce', 'Produisez 3 archers', 3, kind='archer')],
                  after=[("Morwen", "Bien. Ils arrivent.")]),
             dict(say=[("Conseil", "Gardez votre armée près de la base (« Tenir ») : la base tire aussi sur les ennemis.")],
                  do=[('wave', 1, ['soldier'] * 6), ('every', 45, 1, ['soldier'] * 5 + ['archer'] * 2), ('stance1', 'advance')],
                  goals=[G('survive', 'Tenez 100 secondes', 100)],
                  after=[("Morwen", "La relève a tenu.")]),
         ],
         outro=[("Archiviste", "Les téléphones ont changé le monde du jeu. Mais ils ont aussi éteint bien des serveurs.")]),

    dict(id='4.2', chapter=4, title='Le dernier serveur', year='2015', fac='undead', hero=0, enemy='kingdom', diff=0, ehero=0,
         gold=450, camps=False, ai_on=False, teach="Objets de soutien et défense",
         intro=[("Archiviste", "2015. Les serveurs ferment un à un. Le dernier abrite la Cartouche : il ne doit pas tomber.")],
         steps=[
             dict(say=[("Conseil", "Près de votre base, ouvrez la Boutique et achetez un Cor de guerre (130 or).")],
                  goals=[G('buy', 'Achetez un Cor de guerre', 1, key='horn')],
                  after=[("Morwen", "Gardons-le pour le moment critique.")]),
             dict(say=[("Morwen", "Voici leur première vague !")],
                  do=[('wave', 1, ['soldier'] * 6 + ['archer'] * 3)],
                  goals=[G('kills', 'Battez 9 ennemis', 9)],
                  after=[("Conseil", "Quand l'armée se bat, touchez le Cor de guerre en haut : elle frappe plus fort et plus vite pendant 10 s.")]),
             dict(say=[],
                  do=[('every', 45, 1, ['soldier'] * 5 + ['archer'] * 3 + ['heavy'] * 1), ('wave', 1, ['soldier'] * 5 + ['archer'] * 3 + ['heavy'] * 1)],
                  goals=[G('use', 'Utilisez le Cor de guerre'), G('survive', 'Tenez 120 secondes', 120)],
                  after=[("Morwen", "Le dernier serveur tient encore.")]),
         ],
         outro=[("Archiviste", "Les derniers joueurs ont tenu. Mais l'Oubli, lui, n'a pas dit son dernier mot.")]),

    dict(id='4.3', chapter=4, title="L'Oubli", year="Aujourd'hui", fac='undead', hero=0, enemy='horde', diff=0, ehero=0,
         gold=450, camps=False, ai_on=False, hero_level=3, teach="Bataille finale avec des alliés",
         intro=[("Archiviste", "Aujourd'hui. L'Oubli avance sur les jeux d'hier et sur ceux de demain. C'est la dernière bataille pour la Cartouche."),
                ("Morwen", "Seuls, nous ne tiendrons pas. Mais nous ne sommes pas seuls.")],
         steps=[
             dict(say=[("Conseil", "Tenez la ligne en attendant les renforts.")],
                  do=[('wave', 1, ['soldier'] * 6 + ['archer'] * 3), ('every', 40, 1, ['soldier'] * 5 + ['archer'] * 3)],
                  goals=[G('survive', 'Tenez 70 secondes', 70)],
                  after=[]),
             dict(say=[("Aurèle", "Le royaume d'Aurèle répond à l'appel !"),
                       ("Gorak", "La Horde de Gorak aussi !"),
                       ("Ysalen", "Et les Elfes de la nuit. Pour la Cartouche !")],
                  do=[('allies', ['soldier'] * 5 + ['archer'] * 4 + ['knight'] * 2), ('ai_on',), ('stance1', 'advance')],
                  goals=[G('base', "Détruisez la base de l'Oubli")],
                  after=[]),
         ],
         outro=[("Archiviste", "La Cartouche brille encore. Elle se souvient de chaque point lumineux, de chaque salle d'arcade, de chaque serveur."),
                ("Archiviste", "Tant qu'un joueur lance la partie, le monde continue. À vous de jouer.")]),
]

MISSION_BY_ID = {m['id']: m for m in MISSIONS}
ORDER = [m['id'] for m in MISSIONS]


def next_id(mid):
    i = ORDER.index(mid)
    return ORDER[i + 1] if i + 1 < len(ORDER) else None


# --------------------------------------------------------------------------- execution d'une mission
class Mission:
    def __init__(self, mid):
        self.mid = mid
        self.d = MISSION_BY_ID[mid]
        self.step = -1
        self.finished = False
        self.won = False
        self.lost = False
        self.base = {}
        self.t0 = 0.0
        self.repeat = None

    # -- partie
    def create_game(self):
        d = self.d
        g = C.Game(d['fac'], d['enemy'], diff=d.get('diff', 0), hero0=d['hero'], hero1=d.get('ehero', 0))
        g.side[0].gold = d.get('gold', 220)
        g.xp_mult = (d.get('xp', 1.0), g.xp_mult[1])
        lv = d.get('hero_level', 1)
        h = g.heroes[0]
        if lv > 1:
            h.level = lv
            h.xp = C.XP_TOTAL[lv - 1]
            h.points = lv
            g._recalc(h, heal=True)
            h.hp = h.maxhp
        if not d.get('camps', False):
            g.camps = []
            g.mobs = []
        g.ai_on = bool(d.get('ai_on', False))
        if not g.ai_on:
            g.side[1].stance = 'advance'
        if 'ebase' in d:
            g.bases[1].hp = g.bases[1].maxhp = float(d['ebase'])
        return g

    # -- suivi
    def _snapshot(self, g):
        T = g.track
        self.base = dict(dist=T['dist'][0], kills=g.kills[0], casts=T['casts'][0], learned=T['learned'][0], ult=T['ult'][0],
                         camps=T['camps'][0], pr=dict(T['produced'][0]), buy=len(T['bought_log']),
                         use=len(T['used_log']), stance=len(T['stance_log']))
        self.t0 = g.time

    def val(self, g, o):
        T, b, k = g.track, self.base, o['k']
        h = g.heroes[0]
        if k == 'move':
            return T['dist'][0] - b['dist']
        if k == 'kills':
            return g.kills[0] - b['kills']
        if k == 'produce':
            pr = T['produced'][0]
            if o.get('kind'):
                return pr.get(o['kind'], 0) - b['pr'].get(o['kind'], 0)
            return sum(pr.values()) - sum(b['pr'].values())
        if k == 'cast':
            return T['casts'][0] - b['casts']
        if k == 'learn':
            return T['learned'][0] - b['learned']
        if k == 'spells':
            return sum(sp['lv'] for sp in h.spells)
        if k == 'ultlearn':
            return 1 if h.spells[3]['lv'] >= 1 else 0
        if k == 'level':
            return h.level
        if k == 'ult':
            return T['ult'][0] - b['ult']
        if k == 'depth':
            return T['ymax'][0]
        if k == 'camps':
            return T['camps'][0] - b['camps']
        if k == 'buy':
            return sum(1 for t, key in T['bought_log'][b['buy']:] if t == 0 and (not o.get('key') or key == o['key']))
        if k == 'use':
            return sum(1 for t, key in T['used_log'][b['use']:] if t == 0)
        if k == 'stance':
            return 1 if any(t == 0 and s == o['stance'] for t, s in T['stance_log'][b['stance']:]) else 0
        if k == 'survive':
            return g.time - self.t0
        if k == 'base':
            return 1 if g.winner == 0 else 0
        return 0

    def done(self, g, o):
        return self.val(g, o) >= o['n']

    def goals(self):
        if 0 <= self.step < len(self.d['steps']):
            return self.d['steps'][self.step]['goals']
        return []

    def status(self, g):
        out = []
        for o in self.goals():
            v = self.val(g, o)
            txt = o['text']
            if o['n'] > 1 and o['k'] not in ('depth', 'level', 'spells'):
                txt += ' (%d/%d)' % (min(int(v), o['n']), o['n'])
            elif o['k'] in ('level', 'spells'):
                txt += ' (%d/%d)' % (min(int(v), o['n']), o['n'])
            out.append((txt, v >= o['n']))
        return out

    # -- scenario
    def _act(self, g, a):
        k = a[0]
        if k == 'wave':
            g.spawn_wave(a[1], a[2])
            g.side[a[1]].stance = 'advance'
        elif k == 'every':
            self.repeat = [a[1], g.time + a[1], a[2], a[3]]
        elif k == 'ai_on':
            g.ai_on = True
        elif k == 'stance1':
            g.side[1].stance = a[1]
        elif k == 'allies':
            g.spawn_wave(0, a[1])
        elif k == 'gold':
            g.side[0].gold += a[1]

    def _enter(self, g, idx):
        self.step = idx
        self.repeat = None
        self._snapshot(g)
        st = self.d['steps'][idx]
        g.bases[1].locked = not any(o['k'] == 'base' for o in st['goals'])
        for a in st.get('do', []):
            self._act(g, a)
        return list(st.get('say', []))

    def update(self, g, dt):
        """Fait avancer le scenario. Retourne la liste des dialogues (orateur, texte) a afficher maintenant."""
        if self.finished:
            return []
        lines = []
        if self.step < 0:
            lines += self.d.get('intro', [])
            lines += self._enter(g, 0)
            return lines
        if g.winner == 1:
            self.finished = True
            self.lost = True
            return []
        if self.repeat and g.time >= self.repeat[1]:
            g.spawn_wave(self.repeat[2], self.repeat[3])
            g.side[self.repeat[2]].stance = 'advance'
            self.repeat[1] += self.repeat[0]
        st = self.d['steps'][self.step]
        if all(self.done(g, o) for o in st['goals']):
            lines += st.get('after', [])
            if self.step + 1 < len(self.d['steps']):
                lines += self._enter(g, self.step + 1)
            else:
                self.finished = True
                self.won = True
                lines += self.d.get('outro', [])
        return lines
