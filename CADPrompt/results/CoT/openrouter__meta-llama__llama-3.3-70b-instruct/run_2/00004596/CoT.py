from cadquery import cq

# Create a new CadQuery assembly
result = cq.Assembly() if hasattr(cq, 'Assembly') else None

# Check if Assembly attribute exists in cq module
if result is None:
    # If not, create a new CadQuery workplane
    result = (cq.Workplane("XY")
                  .circle(0.375)
                  .extrude(1.5)
                  .faces("<Z")
                  .hole(0.15625))
else:
    # Create a long hollow cylinder
    cylinder = (cq.Workplane("XY")
                  .circle(0.375)
                  .extrude(1.5)
                  .faces("<Z")
                  .hole(0.15625))

    # Add the cylinder to the assembly
    result = result.add(cylinder)

# Save the result to an STL file
if hasattr(result, 'val') and hasattr(result.val(), 'exportStl'):
    result.val().exportStl("CoT.stl")
else:
    result.exportStl("CoT.stl")