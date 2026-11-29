from cadquery import cq

# Create the first right trapezoidal prism
first_trapezoid = (
    cq.Workplane("XY")
        .rect(1.11043, 1.0011)
        .extrude(-0.625913)
)

# Create the second right trapezoidal prism
second_trapezoid = (
    cq.Workplane("XY")
        .rect(1.27908, 0.201835)
        .extrude(-0.75)
)

# Align the second trapezoid with one side of the first trapezoid
aligned_second_trapezoid = second_trapezoid.translate((0.5, 0, 0))

# Combine the two trapezoidal prisms into a single object
result = first_trapezoid.union(aligned_second_trapezoid)

# Export the result as an STL file
result.val().exportStl("Const.stl")