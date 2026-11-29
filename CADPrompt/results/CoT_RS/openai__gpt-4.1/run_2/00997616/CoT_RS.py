import cadquery as cq

# Dimensions
total_width = 1.30586
rect_height = 0.616516
total_height = 1.25576
triangle_height = total_height - rect_height
corner_cut_base = 0.019678
corner_cut_height = 0.101205
extrude_height = 0.023051

# Rectangle base coordinates (centered at origin)
hw = total_width / 2
hh = rect_height / 2

# Pentagon outline vertices, starting from bottom-left and going CCW
# 1. Bottom left (after corner cut)
bl = (-hw + corner_cut_base, -hh)
# 2. Corner cut at bottom-left
cl = (-hw, -hh + corner_cut_height)
# 3. Top left
tl = (-hw, hh)
# 4. Top middle (apex of triangle)
top = (0, hh + triangle_height)
# 5. Top right
tr = (hw, hh)
# 6. Corner cut at bottom-right
cr = (hw, -hh + corner_cut_height)
# 7. Bottom right (after corner cut)
br = (hw - corner_cut_base, -hh)

# Prepare the pentagon profile
pentagon_pts = [bl, cl, tl, top, tr, cr, br]

result = (
    cq.Workplane("XY")
      .polyline(pentagon_pts)
      .close()
      .extrude(extrude_height)
      # Rotate -90 deg about Z axis
      .rotate((0,0,0), (0,0,1), -90)
      # Translate to desired center
      .translate((0.605354, -0.75, 0))
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
