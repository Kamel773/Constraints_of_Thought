import cadquery as cq

# Parameters
total_height = 0.56371
h1 = 0.242143  # First half height
h2 = 0.321568 # Second half height
d1 = 0.332143 # Inner diameter (small)
d2 = 0.728571 # Inner diameter (large)
OD = 1.0       # Outer diameter (arbitrary, must be > d2)

# First section (smaller inner diameter)
pipe1 = (
    cq.Workplane('XY')
    .circle(OD/2)
    .circle(d1/2)
    .extrude(h1)
)

# Second section (larger inner diameter), attached to top of first
pipe2 = (
    pipe1
    .faces('>Z').workplane()
    .circle(OD/2)
    .circle(d2/2)
    .extrude(h2)
)

# Export to STL
pipe2.val().exportStl("ToT.stl")