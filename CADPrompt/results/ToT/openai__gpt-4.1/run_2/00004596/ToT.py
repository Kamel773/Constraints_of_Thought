import cadquery as cq

# Parameters
height = 1.5        # Length of the cylinder
outer_dia = 0.75    # Outer diameter
inner_dia = 0.3125  # Inner diameter

# Create hollow cylinder oriented horizontally (along X)
result = (
    cq.Workplane("XY")
      .circle(outer_dia/2)
      .circle(inner_dia/2)
      .extrude(height)
      .rotate((0,0,0), (0,1,0), 90)
)

result.val().exportStl("ToT.stl")