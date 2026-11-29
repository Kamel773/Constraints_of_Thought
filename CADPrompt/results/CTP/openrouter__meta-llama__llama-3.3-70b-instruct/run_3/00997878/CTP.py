import cadquery as cq

cq.Workplane().rect(0.448905, 0.75).extrude(0.136861).faces('>Z').rect(0.328467, 0.229927).cutThruAll().moveTo(0.448905 / 2 - 0.104015 / 2 - 0.328467 / 2, 0).rect(0.328467, 0.229927).cutThruAll().val().exportStl('CTP.stl')