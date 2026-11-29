import cadquery as cq

# Parameters
d_outer = 1.5  # Outer diameter
height = 0.26068  # Height (thickness of the ring)
hole_reduction = 0.013033 * 2  # Reduction from both sides, so subtract twice

d_inner = d_outer - hole_reduction  # Inner hole diameter

# Create the ring as a face, centered at the origin
result = (
    cq.Workplane('XY')
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height, direction=(0, 1, 0))  # 'direction' is the correct argument
)

# Export to STL
result.val().exportStl("CoT.stl")
