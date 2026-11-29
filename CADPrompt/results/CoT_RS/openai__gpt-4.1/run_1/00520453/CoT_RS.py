import cadquery as cq

# Parameters
g_base = 0.95149   # base length of the triangle
g_height = 0.15482 # height of the triangle
g_extrude = 0.11183 # extrusion height

# Coordinates for the isosceles triangle
# Base centered on X axis at y=0
x0 = -g_base / 2.0
x1 = g_base / 2.0
y_base = 0.0
x_apex = 0.0
y_apex = g_height

# Define the triangle as a wire
triangle = (
    cq.Workplane("XY")
      .polyline([
          (x0, y_base),
          (x1, y_base),
          (x_apex, y_apex),
          (x0, y_base) # close the triangle
      ])
      .close()
)

# Extrude the triangle
triangle_3d = triangle.extrude(g_extrude)

# Export to STL
triangle_3d.val().exportStl("CoT_RS.stl")
