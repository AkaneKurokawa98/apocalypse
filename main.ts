namespace SpriteKind {
    export const objet = SpriteKind.create()
    export const ennemi1 = SpriteKind.create()
    export const ennemi2 = SpriteKind.create()
    export const ennemi3 = SpriteKind.create()
    export const boss = SpriteKind.create()
    export const bosse = SpriteKind.create()
}
controller.B.onEvent(ControllerButtonEvent.Released, function () {
    tiles.setTileAt(mySprite.tilemapLocation(), sprites.castle.rock1)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile3`, function (sprite11, location9) {
    if (checkpoint == 3) {
        info.changeLifeBy(-1)
        tiles.placeOnRandomTile(mySprite, sprites.builtin.brick)
    }
})
scene.onOverlapTile(SpriteKind.Player, sprites.castle.shrub, function (sprite14, location11) {
    game.showLongText("nous allons te donner une énigme, déplace toi sur la lettre corespondante pour valider ta reponce ", DialogLayout.Center)
    tiles.placeOnRandomTile(mySprite, assets.tile`myTile15`)
})
scene.onOverlapTile(SpriteKind.Player, sprites.builtin.crowd0, function (sprite27, location20) {
    game.showLongText("Nous sommes 2 soeurs, aussi fragiles que les ailes d'un papillon mais pourtant, nous pouvons faire disparaitre le monde. Qui sommes-nous ?", DialogLayout.Bottom)
    game.showLongText("A = les paupières   B= le sommeil  C = un trou noir ", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, sprites.builtin.coral0)
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.floorLight0, function (sprite, location) {
    tiles.placeOnRandomTile(mySprite, assets.tile`myTile1`)
    game.showLongText("Bravo, tu as la bave de grenouille", DialogLayout.Bottom)
    game.showLongText("va faire la suite maintenant", DialogLayout.Bottom)
    pause(500)
    info.setLife(10)
    info.changeScoreBy(1)
    tiles.setTileAt(tiles.getTileLocation(54, 61), assets.tile`my intèrdi`)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile22`, function (sprite4, location3) {
    game.showLongText("Appuie sur A pour jeter la potion", DialogLayout.Center)
    tiles.setCurrentTilemap(tilemap`niveau5`)
    game.showLongText("Bravo, ta potion a refermé la faille. Tu as sauvé le monde !!!!!!!!!", DialogLayout.Center)
    game.showLongText("Créatrices : Louise G. Z. et Charlie D.", DialogLayout.Center)
    game.showLongText("Merci d'avoir joué !", DialogLayout.Center)
    game.gameOver(true)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile18`, function (sprite16, location12) {
    info.changeLifeBy(-1)
    game.showLongText("NON ! une bouée n'a pas de lit", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, sprites.castle.rock2)
})
sprites.onOverlap(SpriteKind.ennemi2, SpriteKind.Player, function (sprite25, otherSprite7) {
    info.changeLifeBy(-1)
    tiles.placeOnRandomTile(myEnemy, sprites.castle.tileDarkGrass2)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile17`, function (sprite21, location16) {
    game.showLongText("OUI ! Le lit de la rivière, elle est mouillée car elle est de l'eau et il y a du courant", DialogLayout.Bottom)
    game.showLongText("Bravo, tu as le bonnet du lutin mage. tu peux continuer", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, assets.tile`myTile1`)
    info.changeScoreBy(1)
    tiles.setTileAt(tiles.getTileLocation(53, 87), assets.tile`my intèrdi`)
    tiles.setTileAt(tiles.getTileLocation(54, 87), assets.tile`my intèrdi`)
    tiles.setTileAt(tiles.getTileLocation(55, 87), assets.tile`my intèrdi`)
    tiles.setTileAt(tiles.getTileLocation(55, 88), assets.tile`my intèrdi`)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile9`, function (sprite10, location8) {
    game.showLongText("OUI ! Bravo, tu peux aller à la prochaine énigme", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, sprites.builtin.crowd4)
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.collectibleBlueCrystal, function (sprite18, location14) {
    checkpoint = 3
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile12`, function (sprite9, location7) {
    info.changeLifeBy(-1)
    game.showLongText("NON ! Il y a 365 jours dans une année 7 dans une semaine et 30 a 31 jours par mois", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, sprites.dungeon.darkGroundCenter)
})
scene.onOverlapTile(SpriteKind.Player, sprites.builtin.crowd6, function (sprite6, location5) {
    game.showLongText("J'avance mais je ne marche pas, j'ai un lit mais je ne dore pas, je suis mouillé mais je ne me baigne pas. Qui suis-je ? ", DialogLayout.Bottom)
    game.showLongText("G = des patins à roulette dans l'eau   H = la rivière  I =  une bouée", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, sprites.castle.rock2)
})
scene.onOverlapTile(SpriteKind.Player, sprites.builtin.forestTiles10, function (sprite17, location13) {
    game.showLongText("bravo tu as l'écaille de dragon", DialogLayout.Center)
    game.showLongText("maintenant, dégage d'ici ! et va faire la prochaine épreuve", DialogLayout.Center)
    tiles.placeOnRandomTile(mySprite, assets.tile`myTile1`)
    info.changeScoreBy(1)
    info.setLife(10)
    tiles.setTileAt(tiles.getTileLocation(97, 61), assets.tile`my intèrdi`)
    tiles.setTileAt(tiles.getTileLocation(97, 60), assets.tile`my intèrdi`)
    tiles.setTileAt(tiles.getTileLocation(98, 61), assets.tile`my intèrdi`)
    tiles.setTileAt(tiles.getTileLocation(99, 61), assets.tile`my intèrdi`)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile14`, function (sprite34, location23) {
    info.changeLifeBy(-1)
    game.showLongText("NON ! une éclipse peut se produire 2 a 5 fois par ans .", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, sprites.dungeon.darkGroundCenter)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Enemy, function (sprite33, otherSprite11) {
    sprites.destroyAllSpritesOfKind(SpriteKind.Projectile)
    sprites.destroyAllSpritesOfKind(SpriteKind.Enemy)
    mort_monstrz += 1
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile13`, function (sprite5, location4) {
    game.showLongText("OUI ! Bravo , il y a bien 2 fois la lettre N dans aNNée et 1 fois dans la semaiNe .", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, sprites.builtin.crowd6)
})
controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    projectile = sprites.createProjectileFromSprite(img`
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
        `, mySprite, 50, 50)
    controller.moveSprite(projectile, -11, 50)
})
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite23, otherSprite6) {
    info.changeLifeBy(-1)
    tiles.placeOnRandomTile(enemie_2, sprites.castle.tileDarkGrass2)
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.collectibleRedCrystal, function (sprite31, location22) {
    checkpoint = 1
})
scene.onOverlapTile(SpriteKind.Player, sprites.builtin.crowd4, function (sprite12, location10) {
    game.showLongText("Je suis 2 fois dans l'année, 1 fois dans la semaine, et jamais dans un mois. Qui suis-je ?", DialogLayout.Bottom)
    game.showLongText("D = un jour   E = la lettre N  F = une éclipse ", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, sprites.dungeon.darkGroundCenter)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.boss, function (sprite28, otherSprite8) {
    statusbar.value += -2
    vieboss += -1
    pause(100)
    sprites.destroyAllSpritesOfKind(SpriteKind.Projectile)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`my intèrdi`, function (sprite22, location17) {
    game.showLongText("Tu as déjà fait cette épreuve va en faire une autre", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, assets.tile`myTile1`)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile5`, function (sprite26, location19) {
    if (checkpoint == 1) {
        info.changeLifeBy(-1)
        tiles.placeOnRandomTile(mySprite, sprites.builtin.brick)
    }
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile8`, function (sprite24, location18) {
    if (info.score() != 2) {
        game.showLongText("Il faut avoir fait les 2 autres épreuve pour se mesurer à celle c'y.", DialogLayout.Center)
        game.showLongText("Revient plus tard.", DialogLayout.Center)
        tiles.placeOnRandomTile(mySprite, assets.tile`myTile1`)
    } else {
        game.showLongText("tu vas être mis dans une arène pleine de monstres", DialogLayout.Center)
        game.showLongText("tu les tous ( les 4 monstres ) pour en sortir", DialogLayout.Center)
        game.showLongText("les monstres te suivent, alors reste TOUJOURS en MOUVEMENT", DialogLayout.Center)
        game.showLongText("et ça commence...", DialogLayout.Center)
        game.showLongText("MAINTENANT !", DialogLayout.Center)
        tiles.placeOnRandomTile(mySprite, sprites.castle.tileDarkGrass2)
    }
})
controller.B.onEvent(ControllerButtonEvent.Pressed, function () {
    mySprite.setVelocity(100, 100)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile10`, function (sprite29, location21) {
    info.changeLifeBy(-1)
    game.showLongText("NON ! le sommeille n'a pas de soeur !  ", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, sprites.builtin.coral0)
})
sprites.onOverlap(SpriteKind.ennemi1, SpriteKind.Player, function (sprite15, otherSprite4) {
    info.changeLifeBy(-1)
    tiles.placeOnRandomTile(mySprite2, sprites.castle.tileDarkGrass2)
})
sprites.onOverlap(SpriteKind.boss, SpriteKind.Player, function (sprite13, otherSprite3) {
    info.changeLifeBy(-1)
    tiles.placeOnRandomTile(mySprite, sprites.dungeon.floorLight2)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.ennemi1, function (sprite32, otherSprite10) {
    sprites.destroyAllSpritesOfKind(SpriteKind.Projectile)
    sprites.destroyAllSpritesOfKind(SpriteKind.ennemi1)
    mort_monstrz += 1
})
sprites.onOverlap(SpriteKind.ennemi3, SpriteKind.Player, function (sprite3, otherSprite) {
    info.changeLifeBy(-1)
    tiles.placeOnRandomTile(my_enemie_3, sprites.castle.tileDarkGrass2)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.ennemi3, function (sprite20, otherSprite5) {
    sprites.destroyAllSpritesOfKind(SpriteKind.Projectile)
    sprites.destroyAllSpritesOfKind(SpriteKind.ennemi3)
    mort_monstrz += 1
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile6`, function (sprite2, location2) {
    game.showLongText("A chaque check point, la porte que tu prendras sera décisive pour toi", DialogLayout.Center)
    game.showLongText("l'une te guideras sans embuche ou faux pas. avec l'autre tu perdras du temps, si tu n'en as plus, c'est que tu es lent avec la dernière tu recomenceras et perdras une vie, si c'était la dernière, tans pie !", DialogLayout.Center)
    game.showLongText("n'oublie pas de checker à chaque rond ou carré ", DialogLayout.Center)
    game.showLongText("bonne chance jeune aventurier, et évite de trépasser !", DialogLayout.Center)
    tiles.placeOnRandomTile(mySprite, sprites.builtin.brick)
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile16`, function (sprite19, location15) {
    info.changeLifeBy(-1)
    game.showLongText("NON ! les patins à roulette n'ont pas de lit", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, sprites.castle.rock2)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.bosse, function (sprite8, otherSprite2) {
    sprites.destroyAllSpritesOfKind(SpriteKind.ennemi2)
})
scene.onOverlapTile(SpriteKind.Player, sprites.dungeon.collectibleInsignia, function (sprite36, location25) {
    checkpoint = 2
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile11`, function (sprite35, location24) {
    info.changeLifeBy(-1)
    game.showLongText("NON ! Il existe des troues noirs dans l'univers, mais notre monde est toujours là. ", DialogLayout.Bottom)
    tiles.placeOnRandomTile(mySprite, sprites.builtin.coral0)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.ennemi2, function (sprite30, otherSprite9) {
    sprites.destroyAllSpritesOfKind(SpriteKind.Projectile)
    sprites.destroyAllSpritesOfKind(SpriteKind.ennemi2)
    mort_monstrz += 1
})
scene.onOverlapTile(SpriteKind.Player, assets.tile`myTile4`, function (sprite7, location6) {
    if (checkpoint == 2) {
        info.changeLifeBy(-1)
        tiles.placeOnRandomTile(mySprite, sprites.builtin.brick)
    }
})
let bosse2: Sprite = null
let boutonB = 0
let statusbar: StatusBarSprite = null
let projectile: Sprite = null
let mort_monstrz = 0
let checkpoint = 0
let my_enemie_3: Sprite = null
let enemie_2: Sprite = null
let myEnemy: Sprite = null
let mySprite2: Sprite = null
let mySprite: Sprite = null
music.play(music.stringPlayable("E B C5 A B G A F ", 150), music.PlaybackMode.LoopingInBackground)
game.showLongText(".......APOCALYPSE.......  De Louise G. Z. et Chalie D.", DialogLayout.Full)
game.showLongText("bonjour, je suis le mage de sagesse, tu as été endormi pendant très longtemps, alors je vais te raconter ce qu'il s'est passé : ", DialogLayout.Full)
game.showLongText("il y a 2000 années de ça, une faille s'est ouverte entre ton monde et le mien, qui est peuplé de monstres en tout genre.", DialogLayout.Full)
game.showLongText("ces monstres ont envahi ton monde et ont tué la majorité des gens. mais tu ne peux pas rester là sans rien faire", DialogLayout.Full)
game.showLongText("traverse les 3 épreuves pour récupérer 4 ingrédients pour sauver ton monde ", DialogLayout.Full)
game.showLongText("tu as 10 vies et ton score correspond au nombre d'ingrédients que tu as. appuie sur A pour tirer et sur B brièvement pour poser un caillou et longtemps pour accélérer ", DialogLayout.Full)
game.showLongText("si tu dois recommencer l'épreuve, tu pourras retrouver ton chemin grâce aux cailloux", DialogLayout.Full)
game.showLongText("BONNE CHANCE, et SAUVE LE MONDE !!!!!", DialogLayout.Full)
let vieboss = 5000
info.setScore(0)
tiles.setCurrentTilemap(tilemap`niveau0`)
mySprite = sprites.create(img`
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
    `, SpriteKind.Player)
mySprite.setVelocity(50, 50)
tiles.placeOnRandomTile(mySprite, assets.tile`myTile1`)
controller.moveSprite(mySprite)
info.setLife(10)
scene.cameraFollowSprite(mySprite)
mySprite2 = sprites.create(img`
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
    `, SpriteKind.ennemi1)
tiles.placeOnRandomTile(mySprite2, sprites.castle.tileDarkGrass2)
mySprite2.follow(mySprite, 75)
myEnemy = sprites.create(img`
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
    `, SpriteKind.ennemi2)
tiles.placeOnRandomTile(myEnemy, sprites.castle.tileDarkGrass2)
myEnemy.follow(mySprite, 75)
enemie_2 = sprites.create(img`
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
    `, SpriteKind.Enemy)
tiles.placeOnRandomTile(enemie_2, sprites.castle.tileDarkGrass2)
enemie_2.follow(mySprite, 75)
my_enemie_3 = sprites.create(img`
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
    `, SpriteKind.ennemi3)
tiles.placeOnRandomTile(my_enemie_3, sprites.castle.tileDarkGrass2)
my_enemie_3.follow(mySprite, 75)
forever(function () {
    if (mort_monstrz == 4) {
        tiles.placeOnRandomTile(mySprite, assets.tile`myTile7`)
        mort_monstrz = 0
    }
})
forever(function () {
    if (info.score() == 3) {
        info.setScore(5)
        game.showLongText("Tu dois tuer le boss final pour finir ta potion", DialogLayout.Center)
        game.showLongText("Touche le 50 fois; et ne le laisse pas te toucher reste en mouvement", DialogLayout.Center)
        info.setLife(20)
        boutonB += 1
        tiles.setCurrentTilemap(tilemap`niveau9`)
        mySprite = sprites.create(img`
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
            `, SpriteKind.Player)
        tiles.placeOnRandomTile(mySprite, sprites.dungeon.floorLight2)
        controller.moveSprite(mySprite)
        scene.cameraFollowSprite(mySprite)
        bosse2 = sprites.create(assets.image`myImage`, SpriteKind.boss)
        statusbar = statusbars.create(20, 4, StatusBarKind.Health)
        statusbar.attachToSprite(bosse2)
        vieboss = 50
        tiles.placeOnRandomTile(bosse2, sprites.dungeon.floorLightMoss)
        bosse2.follow(mySprite, 50)
    }
})
forever(function () {
    if (vieboss == 0) {
        sprites.destroyAllSpritesOfKind(SpriteKind.boss)
        game.showLongText("Bravo, tu as tué le roi des monstres et terminé la potion. Referme la faille pour sauver le monde !!", DialogLayout.Full)
        tiles.setCurrentTilemap(tilemap`niveau4`)
        tiles.placeOnRandomTile(mySprite, sprites.castle.tileGrass3)
        vieboss = 1
    }
})
forever(function () {
    music.play(music.stringPlayable("E B C5 A B G A F ", 150), music.PlaybackMode.LoopingInBackground)
})
