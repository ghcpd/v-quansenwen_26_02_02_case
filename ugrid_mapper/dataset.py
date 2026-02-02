"""Dataset container for unstructured grid data."""


class DataVariable:
    """Represents a data variable with dimensions and values.
    
    Attributes:
        dims: Tuple of dimension names
        values: Data values
    """
    
    def __init__(self, dims, values):
        """Initialize a DataVariable.
        
        Args:
            dims: Tuple of dimension names
            values: Data values (list or array)
        """
        self.dims = dims
        self.values = values


class UxDataset:
    """Dataset containing variables on an unstructured grid.
    
    Attributes:
        dims: Dictionary of dimension names to sizes
        data_vars: Dictionary of variable names to DataVariable objects
        grid: Associated Grid object
    """
    
    def __init__(self, dims, data_vars, grid):
        """Initialize a UxDataset.
        
        Args:
            dims: Dictionary mapping dimension names to sizes
            data_vars: Dictionary mapping variable names to DataVariable objects
            grid: Grid object defining the mesh topology
        """
        self.dims = dims
        self.data_vars = data_vars
        self.grid = grid
