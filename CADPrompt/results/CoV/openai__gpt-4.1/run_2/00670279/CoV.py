import cadquery as cq

# Create a workplane on the 'XY' plane
result = (
    cq.Workplane('XY')
    .circle(1.5/2)  # Outer circle
    .circle((1.5-2*0.013033)/2, forConstruction=True)  # Inner construction circle
    .extrude(0.26068, vector=(0,1,0))  # Corrected: replaced 'dir' with 'vector'
)

# Export the solid to STL
result.val().exportStl('CoV.stl')