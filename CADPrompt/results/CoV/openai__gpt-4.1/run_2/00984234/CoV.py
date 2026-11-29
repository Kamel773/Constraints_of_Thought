import cadquery as cq

# Create the outer rectangle as a 2D sketch
outer = cq.Workplane('XY').rect(0.982759, 0.124138, centered=True)

# Define the positions for the cutouts
cut1_center = (-0.4913795 + 0.444828/2, 0)  # Shifted left
cut2_center = (0.4913795 - 0.444828/2, 0)   # Shifted right

# Cut 2 inner rectangles from the outer rectangle
profile = (
    outer
    .cut(
        cq.Workplane('XY').center(*cut1_center).rect(0.444828, 0.124138, centered=True)
    )
    .cut(
        cq.Workplane('XY').center(*cut2_center).rect(0.444828, 0.124138, centered=True)
    )
)

# Extrude the resulting face
result = profile.extrude(0.827586)
# Translate the solid and export
result = result.translate((0, -0.062069, 0.077586))
result.val().exportStl("CoV.stl")