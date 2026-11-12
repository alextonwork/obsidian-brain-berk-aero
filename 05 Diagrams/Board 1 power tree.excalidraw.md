---
excalidraw-plugin: parsed
tags: [excalidraw, diagram]
cssclasses:
  - bk-moc
---
==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'.

Where Board 1 power comes from and where it goes. See [[Battery current vs BATFET limit]] and [[Boost converter current calculation]].

Every box is clickable: it opens the note it names.

# Excalidraw Data

## Text Elements
Board 1 power tree ^hbrpoig8

USB 5 V in ^o2rak1vr

BQ25622 charger ^8hyf9sxm

1S LiHV cell ^xwnrek8p

TPS61088 boost 5 V ^renun5z3

TLV62569 buck 3.3 V ^65fdhjk1

TPS2557 port 1 ^hs1k3aq6

TPS2557 port 2 ^5bhxtpdp

Board 2 ^n8mtzx27

Board 3 ^doecve6p

Sensors, radio, CAN ^1w103dgd

Pyro channels ^3pe29gd8

BATFET ^snd8dudd

VSYS 3.3-4.35 V ^cf07uqnu

5V_SYS ^k28t7a9t

1.80-2.28 A limit ^viqk2919

1.39-1.82 A limit ^txcwnpgw

limiter resistor ^oobmzvre

## Element Links
[[Battery charging CC-CV]]
[[BQ25622]]
[[LiHV cell]]
[[TPS61088]]
[[TLV62569]]
[[TPS2557]]
[[Board 2 perception board]]
[[Board 3 gimbal board]]
[[Decoupling capacitor]]
[[Pyro channel]]
[[Battery current vs BATFET limit]]
[[Boost converter current calculation]]

%%
## Drawing
```json
{
 "type": "excalidraw",
 "version": 2,
 "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
 "elements": [
  {
   "id": "hbrpoig8",
   "type": "text",
   "x": 40,
   "y": -90,
   "width": 316.8,
   "height": 40.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 373399427,
   "version": 1,
   "versionNonce": 1812140442,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "Board 1 power tree",
   "rawText": "Board 1 power tree",
   "originalText": "Board 1 power tree",
   "fontSize": 32,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "middle",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 28,
   "autoResize": true
  },
  {
   "id": "cbfno6b9",
   "type": "rectangle",
   "x": 40,
   "y": 40,
   "width": 200,
   "height": 60,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#00d0ff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 854001194,
   "version": 1,
   "versionNonce": 1801823909,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "o2rak1vr"
    },
    {
     "type": "arrow",
     "id": "pk054nzd"
    }
   ],
   "updated": 1,
   "link": "[[Battery charging CC-CV]]",
   "locked": false
  },
  {
   "id": "o2rak1vr",
   "type": "text",
   "x": 45,
   "y": 57.5,
   "width": 190,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 667779377,
   "version": 1,
   "versionNonce": 924765564,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "USB 5 V in",
   "rawText": "USB 5 V in",
   "originalText": "USB 5 V in",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "cbfno6b9",
   "lineHeight": 1.25,
   "baseline": 18,
   "autoResize": true
  },
  {
   "id": "vgfygwwq",
   "type": "rectangle",
   "x": 320,
   "y": 40,
   "width": 220,
   "height": 60,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ff9a1f",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 186618212,
   "version": 1,
   "versionNonce": 1973214823,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "8hyf9sxm"
    },
    {
     "type": "arrow",
     "id": "pk054nzd"
    },
    {
     "type": "arrow",
     "id": "ayq3s195"
    },
    {
     "type": "arrow",
     "id": "d6fleepz"
    }
   ],
   "updated": 1,
   "link": "[[BQ25622]]",
   "locked": false
  },
  {
   "id": "8hyf9sxm",
   "type": "text",
   "x": 325,
   "y": 57.5,
   "width": 210,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 298737107,
   "version": 1,
   "versionNonce": 196814234,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "BQ25622 charger",
   "rawText": "BQ25622 charger",
   "originalText": "BQ25622 charger",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "vgfygwwq",
   "lineHeight": 1.25,
   "baseline": 18,
   "autoResize": true
  },
  {
   "id": "osfogyr3",
   "type": "rectangle",
   "x": 620,
   "y": 40,
   "width": 220,
   "height": 60,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#00d0ff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1566942274,
   "version": 1,
   "versionNonce": 698594026,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "xwnrek8p"
    },
    {
     "type": "arrow",
     "id": "ayq3s195"
    },
    {
     "type": "arrow",
     "id": "kgyc4om3"
    }
   ],
   "updated": 1,
   "link": "[[LiHV cell]]",
   "locked": false
  },
  {
   "id": "xwnrek8p",
   "type": "text",
   "x": 625,
   "y": 57.5,
   "width": 210,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 701808368,
   "version": 1,
   "versionNonce": 1985392499,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "1S LiHV cell",
   "rawText": "1S LiHV cell",
   "originalText": "1S LiHV cell",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "osfogyr3",
   "lineHeight": 1.25,
   "baseline": 18,
   "autoResize": true
  },
  {
   "id": "yr9oudoc",
   "type": "rectangle",
   "x": 320,
   "y": 180,
   "width": 220,
   "height": 60,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ff9a1f",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1354860541,
   "version": 1,
   "versionNonce": 1722989660,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "renun5z3"
    },
    {
     "type": "arrow",
     "id": "d6fleepz"
    },
    {
     "type": "arrow",
     "id": "zit3uea3"
    },
    {
     "type": "arrow",
     "id": "8n6qiwep"
    },
    {
     "type": "arrow",
     "id": "qhg9jrsn"
    }
   ],
   "updated": 1,
   "link": "[[TPS61088]]",
   "locked": false
  },
  {
   "id": "renun5z3",
   "type": "text",
   "x": 325,
   "y": 197.5,
   "width": 210,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 613628804,
   "version": 1,
   "versionNonce": 1137651679,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "TPS61088 boost 5 V",
   "rawText": "TPS61088 boost 5 V",
   "originalText": "TPS61088 boost 5 V",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "yr9oudoc",
   "lineHeight": 1.25,
   "baseline": 18,
   "autoResize": true
  },
  {
   "id": "ip98q1zx",
   "type": "rectangle",
   "x": 40,
   "y": 330,
   "width": 220,
   "height": 60,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ff9a1f",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 941975481,
   "version": 1,
   "versionNonce": 594130309,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "65fdhjk1"
    },
    {
     "type": "arrow",
     "id": "zit3uea3"
    },
    {
     "type": "arrow",
     "id": "pkl0blv0"
    }
   ],
   "updated": 1,
   "link": "[[TLV62569]]",
   "locked": false
  },
  {
   "id": "65fdhjk1",
   "type": "text",
   "x": 45,
   "y": 347.5,
   "width": 210,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 272849425,
   "version": 1,
   "versionNonce": 1652563014,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "TLV62569 buck 3.3 V",
   "rawText": "TLV62569 buck 3.3 V",
   "originalText": "TLV62569 buck 3.3 V",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "ip98q1zx",
   "lineHeight": 1.25,
   "baseline": 18,
   "autoResize": true
  },
  {
   "id": "y37q9ah8",
   "type": "rectangle",
   "x": 320,
   "y": 330,
   "width": 220,
   "height": 60,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ff9a1f",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1146005449,
   "version": 1,
   "versionNonce": 1461042544,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "hs1k3aq6"
    },
    {
     "type": "arrow",
     "id": "8n6qiwep"
    },
    {
     "type": "arrow",
     "id": "q65qdf1r"
    }
   ],
   "updated": 1,
   "link": "[[TPS2557]]",
   "locked": false
  },
  {
   "id": "hs1k3aq6",
   "type": "text",
   "x": 325,
   "y": 347.5,
   "width": 210,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 767303989,
   "version": 1,
   "versionNonce": 457031005,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "TPS2557 port 1",
   "rawText": "TPS2557 port 1",
   "originalText": "TPS2557 port 1",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "y37q9ah8",
   "lineHeight": 1.25,
   "baseline": 18,
   "autoResize": true
  },
  {
   "id": "t6mjxk87",
   "type": "rectangle",
   "x": 600,
   "y": 330,
   "width": 220,
   "height": 60,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ff9a1f",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 2456274,
   "version": 1,
   "versionNonce": 1392239676,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "5bhxtpdp"
    },
    {
     "type": "arrow",
     "id": "qhg9jrsn"
    },
    {
     "type": "arrow",
     "id": "ej8cx9j1"
    }
   ],
   "updated": 1,
   "link": "[[TPS2557]]",
   "locked": false
  },
  {
   "id": "5bhxtpdp",
   "type": "text",
   "x": 605,
   "y": 347.5,
   "width": 210,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 338258952,
   "version": 1,
   "versionNonce": 367878762,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "TPS2557 port 2",
   "rawText": "TPS2557 port 2",
   "originalText": "TPS2557 port 2",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "t6mjxk87",
   "lineHeight": 1.25,
   "baseline": 18,
   "autoResize": true
  },
  {
   "id": "5e8ii49k",
   "type": "rectangle",
   "x": 320,
   "y": 470,
   "width": 220,
   "height": 60,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffd400",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 1138409540,
   "version": 1,
   "versionNonce": 1817363616,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "n8mtzx27"
    },
    {
     "type": "arrow",
     "id": "q65qdf1r"
    }
   ],
   "updated": 1,
   "link": "[[Board 2 perception board]]",
   "locked": false
  },
  {
   "id": "n8mtzx27",
   "type": "text",
   "x": 325,
   "y": 487.5,
   "width": 210,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1939118224,
   "version": 1,
   "versionNonce": 519709080,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "Board 2",
   "rawText": "Board 2",
   "originalText": "Board 2",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "5e8ii49k",
   "lineHeight": 1.25,
   "baseline": 18,
   "autoResize": true
  },
  {
   "id": "poevb9oo",
   "type": "rectangle",
   "x": 600,
   "y": 470,
   "width": 220,
   "height": 60,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffd400",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 30884439,
   "version": 1,
   "versionNonce": 304912983,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "doecve6p"
    },
    {
     "type": "arrow",
     "id": "ej8cx9j1"
    }
   ],
   "updated": 1,
   "link": "[[Board 3 gimbal board]]",
   "locked": false
  },
  {
   "id": "doecve6p",
   "type": "text",
   "x": 605,
   "y": 487.5,
   "width": 210,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1196050748,
   "version": 1,
   "versionNonce": 2084839400,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "Board 3",
   "rawText": "Board 3",
   "originalText": "Board 3",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "poevb9oo",
   "lineHeight": 1.25,
   "baseline": 18,
   "autoResize": true
  },
  {
   "id": "n8i4p40m",
   "type": "rectangle",
   "x": 40,
   "y": 470,
   "width": 220,
   "height": 60,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#00d0ff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 405126229,
   "version": 1,
   "versionNonce": 416314668,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "1w103dgd"
    },
    {
     "type": "arrow",
     "id": "pkl0blv0"
    }
   ],
   "updated": 1,
   "link": "[[Decoupling capacitor]]",
   "locked": false
  },
  {
   "id": "1w103dgd",
   "type": "text",
   "x": 45,
   "y": 487.5,
   "width": 210,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1729245243,
   "version": 1,
   "versionNonce": 1457293576,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "Sensors, radio, CAN",
   "rawText": "Sensors, radio, CAN",
   "originalText": "Sensors, radio, CAN",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "n8i4p40m",
   "lineHeight": 1.25,
   "baseline": 18,
   "autoResize": true
  },
  {
   "id": "gpmm82i1",
   "type": "rectangle",
   "x": 880,
   "y": 180,
   "width": 220,
   "height": 60,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#00d0ff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 3
   },
   "seed": 788075127,
   "version": 1,
   "versionNonce": 1196342298,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "3pe29gd8"
    },
    {
     "type": "arrow",
     "id": "kgyc4om3"
    }
   ],
   "updated": 1,
   "link": "[[Pyro channel]]",
   "locked": false
  },
  {
   "id": "3pe29gd8",
   "type": "text",
   "x": 885,
   "y": 197.5,
   "width": 210,
   "height": 25.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 63384489,
   "version": 1,
   "versionNonce": 400560568,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "Pyro channels",
   "rawText": "Pyro channels",
   "originalText": "Pyro channels",
   "fontSize": 20,
   "fontFamily": 1,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "gpmm82i1",
   "lineHeight": 1.25,
   "baseline": 18,
   "autoResize": true
  },
  {
   "id": "pk054nzd",
   "type": "arrow",
   "x": 240,
   "y": 70.0,
   "width": 80,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 707111049,
   "version": 1,
   "versionNonce": 1627677156,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     80,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "cbfno6b9",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "vgfygwwq",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "ayq3s195",
   "type": "arrow",
   "x": 540,
   "y": 70.0,
   "width": 80,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 664847320,
   "version": 1,
   "versionNonce": 815605133,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     80,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "vgfygwwq",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "osfogyr3",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "snd8dudd",
   "type": "text",
   "x": 556.9,
   "y": 46.5,
   "width": 46.2,
   "height": 17.5,
   "angle": 0,
   "strokeColor": "#555555",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 2047791083,
   "version": 1,
   "versionNonce": 676168422,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "BATFET",
   "rawText": "BATFET",
   "originalText": "BATFET",
   "fontSize": 14,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "middle",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 12,
   "autoResize": true
  },
  {
   "id": "d6fleepz",
   "type": "arrow",
   "x": 430.0,
   "y": 100,
   "width": 0.0,
   "height": 80,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 514909067,
   "version": 1,
   "versionNonce": 1057486869,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0.0,
     80
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "vgfygwwq",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "yr9oudoc",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "cf07uqnu",
   "type": "text",
   "x": 438.0,
   "y": 131.25,
   "width": 115.50000000000001,
   "height": 17.5,
   "angle": 0,
   "strokeColor": "#555555",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1025148382,
   "version": 1,
   "versionNonce": 1140805650,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "VSYS 3.3-4.35 V",
   "rawText": "VSYS 3.3-4.35 V",
   "originalText": "VSYS 3.3-4.35 V",
   "fontSize": 14,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "middle",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 12,
   "autoResize": true
  },
  {
   "id": "zit3uea3",
   "type": "arrow",
   "x": 320,
   "y": 210.0,
   "width": 60,
   "height": 150.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 429416214,
   "version": 1,
   "versionNonce": 314652385,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -60,
     150.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "yr9oudoc",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "ip98q1zx",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "8n6qiwep",
   "type": "arrow",
   "x": 430.0,
   "y": 240,
   "width": 0.0,
   "height": 90,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1587106771,
   "version": 1,
   "versionNonce": 1224011539,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0.0,
     90
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "yr9oudoc",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "y37q9ah8",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "k28t7a9t",
   "type": "text",
   "x": 438.0,
   "y": 276.25,
   "width": 46.2,
   "height": 17.5,
   "angle": 0,
   "strokeColor": "#555555",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 444900635,
   "version": 1,
   "versionNonce": 576775952,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "5V_SYS",
   "rawText": "5V_SYS",
   "originalText": "5V_SYS",
   "fontSize": 14,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "middle",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 12,
   "autoResize": true
  },
  {
   "id": "qhg9jrsn",
   "type": "arrow",
   "x": 540,
   "y": 210.0,
   "width": 60,
   "height": 150.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1472659627,
   "version": 1,
   "versionNonce": 874443788,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     60,
     150.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "yr9oudoc",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "t6mjxk87",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "q65qdf1r",
   "type": "arrow",
   "x": 430.0,
   "y": 390,
   "width": 0.0,
   "height": 80,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 189351214,
   "version": 1,
   "versionNonce": 15228623,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0.0,
     80
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "y37q9ah8",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "5e8ii49k",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "viqk2919",
   "type": "text",
   "x": 438.0,
   "y": 421.25,
   "width": 130.9,
   "height": 17.5,
   "angle": 0,
   "strokeColor": "#555555",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 41531047,
   "version": 1,
   "versionNonce": 480494665,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "1.80-2.28 A limit",
   "rawText": "1.80-2.28 A limit",
   "originalText": "1.80-2.28 A limit",
   "fontSize": 14,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "middle",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 12,
   "autoResize": true
  },
  {
   "id": "ej8cx9j1",
   "type": "arrow",
   "x": 710.0,
   "y": 390,
   "width": 0.0,
   "height": 80,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 547374339,
   "version": 1,
   "versionNonce": 179653599,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0.0,
     80
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "t6mjxk87",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "poevb9oo",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "txcwnpgw",
   "type": "text",
   "x": 718.0,
   "y": 421.25,
   "width": 130.9,
   "height": 17.5,
   "angle": 0,
   "strokeColor": "#555555",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1745377600,
   "version": 1,
   "versionNonce": 663801534,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "1.39-1.82 A limit",
   "rawText": "1.39-1.82 A limit",
   "originalText": "1.39-1.82 A limit",
   "fontSize": 14,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "middle",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 12,
   "autoResize": true
  },
  {
   "id": "pkl0blv0",
   "type": "arrow",
   "x": 150.0,
   "y": 390,
   "width": 0.0,
   "height": 80,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1065870179,
   "version": 1,
   "versionNonce": 1145921804,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0.0,
     80
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "ip98q1zx",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "n8i4p40m",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "kgyc4om3",
   "type": "arrow",
   "x": 840,
   "y": 70.0,
   "width": 40,
   "height": 140.0,
   "angle": 0,
   "strokeColor": "#e03131",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": {
    "type": 2
   },
   "seed": 1501771492,
   "version": 1,
   "versionNonce": 1310784795,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     40,
     140.0
    ]
   ],
   "lastCommittedPoint": null,
   "startBinding": {
    "elementId": "osfogyr3",
    "focus": 0,
    "gap": 4
   },
   "endBinding": {
    "elementId": "gpmm82i1",
    "focus": 0,
    "gap": 4
   },
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "elbowed": false
  },
  {
   "id": "oobmzvre",
   "type": "text",
   "x": 868.0,
   "y": 131.25,
   "width": 123.20000000000002,
   "height": 17.5,
   "angle": 0,
   "strokeColor": "#555555",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 1,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 1198832729,
   "version": 1,
   "versionNonce": 1508161138,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "limiter resistor",
   "rawText": "limiter resistor",
   "originalText": "limiter resistor",
   "fontSize": 14,
   "fontFamily": 1,
   "textAlign": "left",
   "verticalAlign": "middle",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 12,
   "autoResize": true
  }
 ],
 "appState": {
  "gridSize": null,
  "viewBackgroundColor": "#ffffff"
 },
 "files": {}
}
```
%%