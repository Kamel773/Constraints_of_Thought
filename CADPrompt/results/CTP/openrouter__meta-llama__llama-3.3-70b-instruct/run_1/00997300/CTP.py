import cadquery as cq

cq.Workplane('XY').circle(0.75).extrude(0.375).faces('>Z').hole(0.09375).faces('>Z').hole(0.05625).hole(0.05625, 0.24375 * (-0.5), 0.24375 * (3 ** 0.5 / 2)).hole(0.05625, 0.24375 * (-0.5), 0.24375 * (-3 ** 0.5 / 2)).val().exportStl('CTP.stl')