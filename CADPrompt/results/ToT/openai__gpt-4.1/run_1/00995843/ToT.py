import cadquery as cq

# First cylinder (base)
d1 = 0.567213  # diameter
h1 = 0.5625    # height

# Second cylinder (top tier)
d2 = 0.266022  # diameter
h2 = 0.1875    # height

result = (
    cq.Workplane("XY")
    .circle(d1 / 2)
    .extrude(h1)
    .faces("+Z")
    .workplane()
    .circle(d2 / 2)
    .extrude(h2)
)

result.val().exportStl("ToT.stl")