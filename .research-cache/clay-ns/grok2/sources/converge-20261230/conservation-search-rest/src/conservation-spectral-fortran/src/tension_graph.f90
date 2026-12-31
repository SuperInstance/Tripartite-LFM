!> Module: tension_graph — Graph data structure for Conservation Spectral SDK
module tension_graph
  implicit none
  private

  public :: TensionGraph, tension_graph_create, tension_graph_free

  !> Represents a vertex with an ID and a scalar attribute
  type :: Vertex
    integer         :: id = 0
    double precision :: attribute = 0.0d0
  end type Vertex

  !> Represents a weighted edge
  type :: Edge
    integer          :: from = 0
    integer          :: to   = 0
    double precision :: weight = 0.0d0
  end type Edge

  !> Tension graph: vertices with attributes, weighted edges
  type :: TensionGraph
    integer                      :: n_vertices  = 0
    integer                      :: n_edges     = 0
    integer                      :: cap_edges   = 0
    logical                      :: directed    = .false.
    type(Vertex), allocatable    :: vertices(:)
    type(Edge),   allocatable    :: edges(:)
  contains
    procedure :: add_vertex  => graph_add_vertex
    procedure :: add_edge    => graph_add_edge
    procedure :: attributes  => graph_attributes
  end type TensionGraph

contains

  !> Create a new TensionGraph with n vertices
  function tension_graph_create(n) result(g)
    integer, intent(in) :: n
    type(TensionGraph)  :: g
    g%n_vertices = n
    g%n_edges    = 0
    g%cap_edges  = max(n * 2, 16)
    g%directed   = .false.
    allocate(g%vertices(0:n-1))
    allocate(g%edges(0:g%cap_edges - 1))
  end function tension_graph_create

  !> Free allocations (Fortran handles this on scope exit, but explicit is clean)
  subroutine tension_graph_free(g)
    type(TensionGraph), intent(inout) :: g
    if (allocated(g%vertices)) deallocate(g%vertices)
    if (allocated(g%edges))    deallocate(g%edges)
    g%n_vertices = 0
    g%n_edges    = 0
    g%cap_edges  = 0
  end subroutine tension_graph_free

  !> Set vertex attribute by index (0-based)
  subroutine graph_add_vertex(self, id, attr)
    class(TensionGraph), intent(inout) :: self
    integer,             intent(in)    :: id
    double precision,    intent(in)    :: attr

    if (id < 0 .or. id >= self%n_vertices) return
    self%vertices(id)%id        = id
    self%vertices(id)%attribute = attr
  end subroutine graph_add_vertex

  !> Add a weighted edge; grows edge storage if needed
  subroutine graph_add_edge(self, from, to, weight)
    class(TensionGraph), intent(inout) :: self
    integer,             intent(in)    :: from, to
    double precision,    intent(in)    :: weight
    type(Edge), allocatable :: tmp(:)
    integer :: new_cap

    if (from < 0 .or. from >= self%n_vertices) return
    if (to   < 0 .or. to   >= self%n_vertices) return

    ! Grow if needed
    if (self%n_edges >= self%cap_edges) then
      new_cap = self%cap_edges * 2
      allocate(tmp(0:new_cap - 1))
      tmp(0:self%cap_edges - 1) = self%edges(0:self%cap_edges - 1)
      call move_alloc(tmp, self%edges)
      self%cap_edges = new_cap
    end if

    self%edges(self%n_edges)%from   = from
    self%edges(self%n_edges)%to     = to
    self%edges(self%n_edges)%weight = weight
    self%n_edges = self%n_edges + 1
  end subroutine graph_add_edge

  !> Return array of vertex attributes
  function graph_attributes(self) result(attrs)
    class(TensionGraph), intent(in) :: self
    double precision, allocatable   :: attrs(:)
    integer :: i
    allocate(attrs(1:self%n_vertices))
    do i = 1, self%n_vertices
      attrs(i) = self%vertices(i - 1)%attribute
    end do
  end function graph_attributes

end module tension_graph
