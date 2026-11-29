import cadquery as cq

cq.Workplane('XY').rect(0.908225, 0.333015).extrude(0.006055).faces('>Z').fillet(0.001).vertices().rect(0.090822, 0.090822).extrude(-0.006055).faces('>Z').fillet(0.001).val().exportStl('CTP.stl')