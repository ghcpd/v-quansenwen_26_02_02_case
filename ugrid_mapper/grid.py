"""Grid representation for unstructured meshes."""


class Grid:
    """Represents an unstructured grid following UGRID conventions.
    
    Attributes:
        n_face: Number of face elements in the grid
        n_node: Number of node elements in the grid
        n_edge: Number of edge elements in the grid
        source_dims_dict: Mapping from original dimension names to UGRID names
    """
    
    def __init__(self, n_face=0, n_node=0, n_edge=0, source_dims_dict=None):
        """Initialize a Grid object.
        
        Args:
            n_face: Number of faces
            n_node: Number of nodes
            n_edge: Number of edges
            source_dims_dict: Dictionary mapping source dims to UGRID dims
        """
        self._n_face = n_face
        self._n_node = n_node
        self._n_edge = n_edge
        self._source_dims_dict = source_dims_dict if source_dims_dict is not None else {}
    
    @property
    def n_face(self):
        """Number of faces in the grid."""
        return self._n_face
    
    @property
    def n_node(self):
        """Number of nodes in the grid."""
        return self._n_node
    
    @property
    def n_edge(self):
        """Number of edges in the grid."""
        return self._n_edge
    
    @property
    def source_dims_dict(self):
        """Mapping from source dimension names to UGRID conventions."""
        return self._source_dims_dict
