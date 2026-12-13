@namespace
class SpriteKind:
    objet = SpriteKind.create()
    ennemi1 = SpriteKind.create()
    ennemi2 = SpriteKind.create()
    ennemi3 = SpriteKind.create()
    boss = SpriteKind.create()
    bosse = SpriteKind.create()

def on_b_released():
    tiles.set_tile_at(mySprite.tilemap_location(), sprites.castle.rock1)
controller.B.on_event(ControllerButtonEvent.RELEASED, on_b_released)

def on_overlap_tile(sprite, location):
    tiles.place_on_random_tile(mySprite, assets.tile("""
        myTile1
        """))
    game.show_long_text("Bravo, tu as la bave de grenouille", DialogLayout.BOTTOM)
    game.show_long_text("va faire la suite maintenant", DialogLayout.BOTTOM)
    pause(500)
    info.set_life(10)
    info.change_score_by(1)
    tiles.set_tile_at(tiles.get_tile_location(54, 61),
        assets.tile("""
            my intèrdi
            """))
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.floor_light0,
    on_overlap_tile)

def on_overlap_tile2(sprite2, location2):
    game.show_long_text("A chaque check point, la porte que tu prendras sera décisive pour toi",
        DialogLayout.CENTER)
    game.show_long_text("l'une te guideras sans embuche ou faux pas. avec l'autre tu perdras du temps, si tu n'en as plus, c'est que tu es lent avec la dernière tu recomenceras et perdras une vie, si c'était la dernière, tans pie !",
        DialogLayout.CENTER)
    game.show_long_text("n'oublie pas de checker à chaque rond ou carré ",
        DialogLayout.CENTER)
    game.show_long_text("bonne chance jeune aventurier, et évite de trépasser !",
        DialogLayout.CENTER)
    tiles.place_on_random_tile(mySprite, sprites.builtin.brick)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile6
        """),
    on_overlap_tile2)

def on_on_overlap(sprite3, otherSprite):
    info.change_life_by(-1)
    tiles.place_on_random_tile(my_enemie_3, sprites.castle.tile_dark_grass2)
sprites.on_overlap(SpriteKind.ennemi3, SpriteKind.player, on_on_overlap)

def on_overlap_tile3(sprite4, location3):
    game.show_long_text("Appuie sur A pour jeter la potion", DialogLayout.CENTER)
    tiles.set_current_tilemap(tilemap("""
        niveau5
        """))
    game.show_long_text("Bravo, ta potion a refermé la faille. Tu as sauvé le monde !!!!!!!!!",
        DialogLayout.CENTER)
    game.show_long_text("Créatrices : Louise G. Z. et Charlie D.",
        DialogLayout.CENTER)
    game.show_long_text("Merci d'avoir joué !", DialogLayout.CENTER)
    game.game_over(True)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile22
        """),
    on_overlap_tile3)

def on_overlap_tile4(sprite5, location4):
    game.show_long_text("OUI ! Bravo , il y a bien 2 fois la lettre N dans aNNée et 1 fois dans la semaiNe .",
        DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, sprites.builtin.crowd6)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile13
        """),
    on_overlap_tile4)

def on_overlap_tile5(sprite6, location5):
    game.show_long_text("J'avance mais je ne marche pas, j'ai un lit mais je ne dore pas, je suis mouillé mais je ne me baigne pas. Qui suis-je ? ",
        DialogLayout.BOTTOM)
    game.show_long_text("G = des patins à roulette dans l'eau   H = la rivière  I =  une bouée",
        DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, sprites.castle.rock2)
scene.on_overlap_tile(SpriteKind.player, sprites.builtin.crowd6, on_overlap_tile5)

def on_overlap_tile6(sprite7, location6):
    if checkpoint == 2:
        info.change_life_by(-1)
        tiles.place_on_random_tile(mySprite, sprites.builtin.brick)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile4
        """),
    on_overlap_tile6)

def on_on_overlap2(sprite8, otherSprite2):
    sprites.destroy_all_sprites_of_kind(SpriteKind.ennemi2)
sprites.on_overlap(SpriteKind.projectile, SpriteKind.bosse, on_on_overlap2)

def on_overlap_tile7(sprite9, location7):
    info.change_life_by(-1)
    game.show_long_text("NON ! Il y a 365 jours dans une année 7 dans une semaine et 30 a 31 jours par mois",
        DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, sprites.dungeon.dark_ground_center)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile12
        """),
    on_overlap_tile7)

def on_overlap_tile8(sprite10, location8):
    game.show_long_text("OUI ! Bravo, tu peux aller à la prochaine énigme",
        DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, sprites.builtin.crowd4)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile9
        """),
    on_overlap_tile8)

def on_overlap_tile9(sprite11, location9):
    if checkpoint == 3:
        info.change_life_by(-1)
        tiles.place_on_random_tile(mySprite, sprites.builtin.brick)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile3
        """),
    on_overlap_tile9)

def on_overlap_tile10(sprite12, location10):
    game.show_long_text("Je suis 2 fois dans l'année, 1 fois dans la semaine, et jamais dans un mois. Qui suis-je ?",
        DialogLayout.BOTTOM)
    game.show_long_text("D = un jour   E = la lettre N  F = une éclipse ",
        DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, sprites.dungeon.dark_ground_center)
scene.on_overlap_tile(SpriteKind.player, sprites.builtin.crowd4, on_overlap_tile10)

def on_on_overlap3(sprite13, otherSprite3):
    info.change_life_by(-1)
    tiles.place_on_random_tile(mySprite, sprites.dungeon.floor_light2)
sprites.on_overlap(SpriteKind.boss, SpriteKind.player, on_on_overlap3)

def on_overlap_tile11(sprite14, location11):
    game.show_long_text("nous allons te donner une énigme, déplace toi sur la lettre corespondante pour valider ta reponce ",
        DialogLayout.CENTER)
    tiles.place_on_random_tile(mySprite, assets.tile("""
        myTile15
        """))
scene.on_overlap_tile(SpriteKind.player, sprites.castle.shrub, on_overlap_tile11)

def on_on_overlap4(sprite15, otherSprite4):
    info.change_life_by(-1)
    tiles.place_on_random_tile(mySprite2, sprites.castle.tile_dark_grass2)
sprites.on_overlap(SpriteKind.ennemi1, SpriteKind.player, on_on_overlap4)

def on_overlap_tile12(sprite16, location12):
    info.change_life_by(-1)
    game.show_long_text("NON ! une bouée n'a pas de lit", DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, sprites.castle.rock2)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile18
        """),
    on_overlap_tile12)

def on_overlap_tile13(sprite17, location13):
    game.show_long_text("bravo tu as l'écaille de dragon", DialogLayout.CENTER)
    game.show_long_text("maintenant, dégage d'ici ! et va faire la prochaine épreuve",
        DialogLayout.CENTER)
    tiles.place_on_random_tile(mySprite, assets.tile("""
        myTile1
        """))
    info.change_score_by(1)
    info.set_life(10)
    tiles.set_tile_at(tiles.get_tile_location(97, 61),
        assets.tile("""
            my intèrdi
            """))
    tiles.set_tile_at(tiles.get_tile_location(97, 60),
        assets.tile("""
            my intèrdi
            """))
    tiles.set_tile_at(tiles.get_tile_location(98, 61),
        assets.tile("""
            my intèrdi
            """))
    tiles.set_tile_at(tiles.get_tile_location(99, 61),
        assets.tile("""
            my intèrdi
            """))
scene.on_overlap_tile(SpriteKind.player,
    sprites.builtin.forest_tiles10,
    on_overlap_tile13)

def on_a_pressed():
    global projectile
    projectile = sprites.create_projectile_from_sprite(img("""
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . 5 7 4 5 . . . . . .
            . . . . 5 5 7 5 f 4 5 . . . . .
            . . . . 4 f 7 7 7 4 5 . . . . .
            . . . . 4 f f 7 4 f 5 5 . . . .
            . . . . 5 7 7 4 f f 5 . . . . .
            . . . . . 7 4 4 f 4 . . . . . .
            . . . . . . 5 7 7 . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            . . . . . . . . . . . . . . . .
            """),
        mySprite,
        50,
        50)
    controller.move_sprite(projectile, -11, 50)
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_overlap_tile14(sprite18, location14):
    global checkpoint
    checkpoint = 3
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.collectible_blue_crystal,
    on_overlap_tile14)

def on_overlap_tile15(sprite19, location15):
    info.change_life_by(-1)
    game.show_long_text("NON ! les patins à roulette n'ont pas de lit",
        DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, sprites.castle.rock2)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile16
        """),
    on_overlap_tile15)

def on_on_overlap5(sprite20, otherSprite5):
    global mort_monstrz
    sprites.destroy_all_sprites_of_kind(SpriteKind.projectile)
    sprites.destroy_all_sprites_of_kind(SpriteKind.ennemi3)
    mort_monstrz += 1
sprites.on_overlap(SpriteKind.projectile, SpriteKind.ennemi3, on_on_overlap5)

def on_overlap_tile16(sprite21, location16):
    game.show_long_text("OUI ! Le lit de la rivière, elle est mouillée car elle est de l'eau et il y a du courant",
        DialogLayout.BOTTOM)
    game.show_long_text("Bravo, tu as le bonnet du lutin mage. tu peux continuer",
        DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, assets.tile("""
        myTile1
        """))
    info.change_score_by(1)
    tiles.set_tile_at(tiles.get_tile_location(53, 87),
        assets.tile("""
            my intèrdi
            """))
    tiles.set_tile_at(tiles.get_tile_location(54, 87),
        assets.tile("""
            my intèrdi
            """))
    tiles.set_tile_at(tiles.get_tile_location(55, 87),
        assets.tile("""
            my intèrdi
            """))
    tiles.set_tile_at(tiles.get_tile_location(55, 88),
        assets.tile("""
            my intèrdi
            """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile17
        """),
    on_overlap_tile16)

def on_overlap_tile17(sprite22, location17):
    game.show_long_text("Tu as déjà fait cette épreuve va en faire une autre",
        DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, assets.tile("""
        myTile1
        """))
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        my intèrdi
        """),
    on_overlap_tile17)

def on_on_overlap6(sprite23, otherSprite6):
    info.change_life_by(-1)
    tiles.place_on_random_tile(enemie_2, sprites.castle.tile_dark_grass2)
sprites.on_overlap(SpriteKind.enemy, SpriteKind.player, on_on_overlap6)

def on_b_pressed():
    mySprite.set_velocity(100, 100)
controller.B.on_event(ControllerButtonEvent.PRESSED, on_b_pressed)

def on_overlap_tile18(sprite24, location18):
    if info.score() != 2:
        game.show_long_text("Il faut avoir fait les 2 autres épreuve pour se mesurer à celle c'y.",
            DialogLayout.CENTER)
        game.show_long_text("Revient plus tard.", DialogLayout.CENTER)
        tiles.place_on_random_tile(mySprite, assets.tile("""
            myTile1
            """))
    else:
        game.show_long_text("tu vas être mis dans une arène pleine de monstres",
            DialogLayout.CENTER)
        game.show_long_text("tu les tous ( les 4 monstres ) pour en sortir",
            DialogLayout.CENTER)
        game.show_long_text("les monstres te suivent, alors reste TOUJOURS en MOUVEMENT",
            DialogLayout.CENTER)
        game.show_long_text("et ça commence...", DialogLayout.CENTER)
        game.show_long_text("MAINTENANT !", DialogLayout.CENTER)
        tiles.place_on_random_tile(mySprite, sprites.castle.tile_dark_grass2)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile8
        """),
    on_overlap_tile18)

def on_on_overlap7(sprite25, otherSprite7):
    info.change_life_by(-1)
    tiles.place_on_random_tile(myEnemy, sprites.castle.tile_dark_grass2)
sprites.on_overlap(SpriteKind.ennemi2, SpriteKind.player, on_on_overlap7)

def on_overlap_tile19(sprite26, location19):
    if checkpoint == 1:
        info.change_life_by(-1)
        tiles.place_on_random_tile(mySprite, sprites.builtin.brick)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile5
        """),
    on_overlap_tile19)

def on_overlap_tile20(sprite27, location20):
    game.show_long_text("Nous sommes 2 soeurs, aussi fragiles que les ailes d'un papillon mais pourtant, nous pouvons faire disparaitre le monde. Qui sommes-nous ?",
        DialogLayout.BOTTOM)
    game.show_long_text("A = les paupières   B= le sommeil  C = un trou noir ",
        DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, sprites.builtin.coral0)
scene.on_overlap_tile(SpriteKind.player, sprites.builtin.crowd0, on_overlap_tile20)

def on_on_overlap8(sprite28, otherSprite8):
    global vieboss
    statusbar.value += -2
    vieboss += -1
    pause(100)
    sprites.destroy_all_sprites_of_kind(SpriteKind.projectile)
sprites.on_overlap(SpriteKind.projectile, SpriteKind.boss, on_on_overlap8)

def on_overlap_tile21(sprite29, location21):
    info.change_life_by(-1)
    game.show_long_text("NON ! le sommeille n'a pas de soeur !  ",
        DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, sprites.builtin.coral0)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile10
        """),
    on_overlap_tile21)

def on_on_overlap9(sprite30, otherSprite9):
    global mort_monstrz
    sprites.destroy_all_sprites_of_kind(SpriteKind.projectile)
    sprites.destroy_all_sprites_of_kind(SpriteKind.ennemi2)
    mort_monstrz += 1
sprites.on_overlap(SpriteKind.projectile, SpriteKind.ennemi2, on_on_overlap9)

def on_overlap_tile22(sprite31, location22):
    global checkpoint
    checkpoint = 1
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.collectible_red_crystal,
    on_overlap_tile22)

def on_on_overlap10(sprite32, otherSprite10):
    global mort_monstrz
    sprites.destroy_all_sprites_of_kind(SpriteKind.projectile)
    sprites.destroy_all_sprites_of_kind(SpriteKind.ennemi1)
    mort_monstrz += 1
sprites.on_overlap(SpriteKind.projectile, SpriteKind.ennemi1, on_on_overlap10)

def on_on_overlap11(sprite33, otherSprite11):
    global mort_monstrz
    sprites.destroy_all_sprites_of_kind(SpriteKind.projectile)
    sprites.destroy_all_sprites_of_kind(SpriteKind.enemy)
    mort_monstrz += 1
sprites.on_overlap(SpriteKind.projectile, SpriteKind.enemy, on_on_overlap11)

def on_overlap_tile23(sprite34, location23):
    info.change_life_by(-1)
    game.show_long_text("NON ! une éclipse peut se produire 2 a 5 fois par ans .",
        DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, sprites.dungeon.dark_ground_center)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile14
        """),
    on_overlap_tile23)

def on_overlap_tile24(sprite35, location24):
    info.change_life_by(-1)
    game.show_long_text("NON ! Il existe des troues noirs dans l'univers, mais notre monde est toujours là. ",
        DialogLayout.BOTTOM)
    tiles.place_on_random_tile(mySprite, sprites.builtin.coral0)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile11
        """),
    on_overlap_tile24)

def on_overlap_tile25(sprite36, location25):
    global checkpoint
    checkpoint = 2
scene.on_overlap_tile(SpriteKind.player,
    sprites.dungeon.collectible_insignia,
    on_overlap_tile25)

bosse2: Sprite = None
boutonB = 0
statusbar: StatusBarSprite = None
mort_monstrz = 0
projectile: Sprite = None
checkpoint = 0
my_enemie_3: Sprite = None
enemie_2: Sprite = None
myEnemy: Sprite = None
mySprite2: Sprite = None
mySprite: Sprite = None
music.play(music.string_playable("E B C5 A B G A F ", 150),
    music.PlaybackMode.LOOPING_IN_BACKGROUND)
game.show_long_text(".......APOCALYPSE.......  De Louise G. Z. et Chalie D.",
    DialogLayout.FULL)
game.show_long_text("bonjour, je suis le mage de sagesse, tu as été endormi pendant très longtemps, alors je vais te raconter ce qu'il s'est passé : ",
    DialogLayout.FULL)
game.show_long_text("il y a 2000 années de ça, une faille s'est ouverte entre ton monde et le mien, qui est peuplé de monstres en tout genre.",
    DialogLayout.FULL)
game.show_long_text("ces monstres ont envahi ton monde et ont tué la majorité des gens. mais tu ne peux pas rester là sans rien faire",
    DialogLayout.FULL)
game.show_long_text("traverse les 3 épreuves pour récupérer 4 ingrédients pour sauver ton monde ",
    DialogLayout.FULL)
game.show_long_text("tu as 10 vies et ton score correspond au nombre d'ingrédients que tu as. appuie sur A pour tirer et sur B brièvement pour poser un caillou et longtemps pour accélérer ",
    DialogLayout.FULL)
game.show_long_text("si tu dois recommencer l'épreuve, tu pourras retrouver ton chemin grâce aux cailloux",
    DialogLayout.FULL)
game.show_long_text("BONNE CHANCE, et SAUVE LE MONDE !!!!!", DialogLayout.FULL)
vieboss = 5000
info.set_score(0)
tiles.set_current_tilemap(tilemap("""
    niveau0
    """))
mySprite = sprites.create(img("""
        . . . . . . f f f f . . . . . .
        . . . . f f f 2 2 f f f . . . .
        . . . f f f 2 2 2 2 f f f . . .
        . . f f f e e e e e e f f f . .
        . . f f e 2 2 2 2 2 2 e e f . .
        . . f e 2 f f f f f f 2 e f . .
        . . f f f f e e e e f f f f . .
        . f f e f b f 4 4 f b f e f f .
        . f e e 4 1 f d d f 1 4 e e f .
        . . f e e d d d d d d e e f . .
        . . . f e e 4 4 4 4 e e f . . .
        . . e 4 f 2 2 2 2 2 2 f 4 e . .
        . . 4 d f 2 2 2 2 2 2 f d 4 . .
        . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
        . . . . . f f f f f f . . . . .
        . . . . . f f . . f f . . . . .
        """),
    SpriteKind.player)
mySprite.set_velocity(50, 50)
tiles.place_on_random_tile(mySprite, assets.tile("""
    myTile1
    """))
controller.move_sprite(mySprite)
info.set_life(10)
scene.camera_follow_sprite(mySprite)
mySprite2 = sprites.create(img("""
        ........................
        ........................
        ........................
        ........................
        ..........ffff..........
        ........ff1111ff........
        .......fb111111bf.......
        .......f11111111f.......
        ......fd11111111df......
        ......fd11111111df......
        ......fddd1111dddf......
        ......fbdb.dd.bdbf......
        ......fcdc.11.cdcf......
        .......fb111111bf.......
        ......fffcdb1bdffff.....
        ....fc111cbfbfc111cf....
        ....f1b1b1ffff1b1b1f....
        ....fbfbffffffbfbfbf....
        .........ffffff.........
        ...........fff..........
        ........................
        ........................
        ........................
        ........................
        """),
    SpriteKind.ennemi1)
tiles.place_on_random_tile(mySprite2, sprites.castle.tile_dark_grass2)
mySprite2.follow(mySprite, 75)
myEnemy = sprites.create(img("""
        ........................
        ........................
        ........................
        ........................
        ..........ffff..........
        ........ff1111ff........
        .......fb111111bf.......
        .......f11111111f.......
        ......fd11111111df......
        ......fd11111111df......
        ......fddd1111dddf......
        ......fbdb.dd.bdbf......
        ......fcdc.11.cdcf......
        .......fb111111bf.......
        ......fffcdb1bdffff.....
        ....fc111cbfbfc111cf....
        ....f1b1b1ffff1b1b1f....
        ....fbfbffffffbfbfbf....
        .........ffffff.........
        ...........fff..........
        ........................
        ........................
        ........................
        ........................
        """),
    SpriteKind.ennemi2)
tiles.place_on_random_tile(myEnemy, sprites.castle.tile_dark_grass2)
myEnemy.follow(mySprite, 75)
enemie_2 = sprites.create(img("""
        ........................
        ........................
        ........................
        ........................
        ..........ffff..........
        ........ff1111ff........
        .......fb111111bf.......
        .......f11111111f.......
        ......fd11111111df......
        ......fd11111111df......
        ......fddd1111dddf......
        ......fbdb.dd.bdbf......
        ......fcdc.11.cdcf......
        .......fb111111bf.......
        ......fffcdb1bdffff.....
        ....fc111cbfbfc111cf....
        ....f1b1b1ffff1b1b1f....
        ....fbfbffffffbfbfbf....
        .........ffffff.........
        ...........fff..........
        ........................
        ........................
        ........................
        ........................
        """),
    SpriteKind.enemy)
tiles.place_on_random_tile(enemie_2, sprites.castle.tile_dark_grass2)
enemie_2.follow(mySprite, 75)
my_enemie_3 = sprites.create(img("""
        ........................
        ........................
        ........................
        ........................
        ..........ffff..........
        ........ff1111ff........
        .......fb111111bf.......
        .......f11111111f.......
        ......fd11111111df......
        ......fd11111111df......
        ......fddd1111dddf......
        ......fbdb.dd.bdbf......
        ......fcdc.11.cdcf......
        .......fb111111bf.......
        ......fffcdb1bdffff.....
        ....fc111cbfbfc111cf....
        ....f1b1b1ffff1b1b1f....
        ....fbfbffffffbfbfbf....
        .........ffffff.........
        ...........fff..........
        ........................
        ........................
        ........................
        ........................
        """),
    SpriteKind.ennemi3)
tiles.place_on_random_tile(my_enemie_3, sprites.castle.tile_dark_grass2)
my_enemie_3.follow(mySprite, 75)

def on_forever():
    global mort_monstrz
    if mort_monstrz == 4:
        tiles.place_on_random_tile(mySprite, assets.tile("""
            myTile7
            """))
        mort_monstrz = 0
forever(on_forever)

def on_forever2():
    global boutonB, mySprite, bosse2, statusbar, vieboss
    if info.score() == 3:
        info.set_score(5)
        game.show_long_text("Tu dois tuer le boss secondaire pour finir ta potion",
            DialogLayout.CENTER)
        game.show_long_text("Touche le 50 fois; et ne le laisse pas te toucher reste en mouvement",
            DialogLayout.CENTER)
        info.set_life(20)
        boutonB += 1
        tiles.set_current_tilemap(tilemap("""
            niveau9
            """))
        mySprite = sprites.create(img("""
                . . . . . . f f f f . . . . . .
                . . . . f f f 2 2 f f f . . . .
                . . . f f f 2 2 2 2 f f f . . .
                . . f f f e e e e e e f f f . .
                . . f f e 2 2 2 2 2 2 e e f . .
                . . f e 2 f f f f f f 2 e f . .
                . . f f f f e e e e f f f f . .
                . f f e f b f 4 4 f b f e f f .
                . f e e 4 1 f d d f 1 4 e e f .
                . . f e e d d d d d d e e f . .
                . . . f e e 4 4 4 4 e e f . . .
                . . e 4 f 2 2 2 2 2 2 f 4 e . .
                . . 4 d f 2 2 2 2 2 2 f d 4 . .
                . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """),
            SpriteKind.player)
        tiles.place_on_random_tile(mySprite, sprites.dungeon.floor_light2)
        controller.move_sprite(mySprite)
        scene.camera_follow_sprite(mySprite)
        bosse2 = sprites.create(assets.image("""
            myImage
            """), SpriteKind.boss)
        statusbar = statusbars.create(20, 4, StatusBarKind.health)
        statusbar.attach_to_sprite(bosse2)
        vieboss = 50
        tiles.place_on_random_tile(bosse2, sprites.dungeon.floor_light_moss)
        bosse2.follow(mySprite, 50)
forever(on_forever2)

def on_forever3():
    if vieboss <= 0:
        sprites.destroy_all_sprites_of_kind(SpriteKind.boss)
        game.show_long_text("Bravo, tu as tué le roi des monstres et terminé la potion. Referme la faille pour sauver le monde !!",
            DialogLayout.FULL)
        tiles.set_current_tilemap(tilemap("""
            niveau4
            """))
        tiles.place_on_random_tile(mySprite, sprites.castle.tile_grass3)
forever(on_forever3)

def on_forever4():
    if controller.B.is_pressed():
        music.stop_all_sounds()
    else:
        music.play(music.string_playable("E B C5 A B G A F ", 150),
            music.PlaybackMode.LOOPING_IN_BACKGROUND)
forever(on_forever4)
