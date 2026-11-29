from cadquery import cq

tag = (cq.Workplane("XY")
      .rect(1.08869, 0.870954)
      .fillet(0.217746)
      .extrude(0.108869)
      .faces('>Z')
      .workplane(offset=-0.108869/2 + 0.028625)
      .circle(0.195965/2).cutThruAll()
      ).val()
print(tag)
print(tag.exportStl("CoT_RS.stl"))