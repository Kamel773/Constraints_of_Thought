import cadquery as cq

# Parameters
gross_length = 1.0
gross_width = 0.1
gross_height = 1.25
extrude_extra = 0.01  # slight extrusion

hole_length = 0.5
hole_width = gross_width  # 0.1
hole_height = 0.075
hole_padding = 0.25  # distance from base of prism to bottom of hole

# Create base prism and slightly extrude
gross_prism = (
    cq.Workplane('XY')
    .box(gross_length, gross_width, gross_height)
    .faces('>Z').workplane()
    .rect(gross_length, gross_width)
    .extrude(extrude_extra)
)

# Create hole as a box and cut it from the base prism
hole_center_z = -gross_height / 2 + hole_padding + hole_height / 2
hole = (
    cq.Workplane('XY')
    .box(hole_length, hole_width, hole_height)
    .translate((0, 0, hole_center_z))
)

# Cut the hole
result = gross_prism.cut(hole)

# Optionally, move the object for better visualization
result = result.translate((0.5, 0, 0.7))

# Export to STL
result.val().exportStl("CoT_RS.stl")
