def outer_function():
  x = 200 
  # Initialized in outer function

  def inner_function():
    print("harsh gupta",x + x*500)
  inner_function()

outer_function()
# Output: 200
