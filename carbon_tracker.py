def estimate_carbon(area_hectares, tree_density):
    carbon_per_tree = 22  # kg/year
    total_trees = area_hectares * tree_density
    total_carbon = total_trees * carbon_per_tree
    return total_carbon

# Example usage
area = 10  # hectares
density = 1000  # trees per hectare
print(f"Estimated annual carbon sequestration: {estimate_carbon(area, density)} kg")
