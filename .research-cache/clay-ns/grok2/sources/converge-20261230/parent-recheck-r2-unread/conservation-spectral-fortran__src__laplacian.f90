!> Module: laplacian — Laplacian matrix construction for spectral analysis
module laplacian_mod
  use tension_graph, only: TensionGraph
  implicit none
  private

  public :: LaplacianMatrix, build_laplacian, laplacian_free

  !> Dense Laplacian matrix
  type :: LaplacianMatrix
    integer                       :: n = 0
    logical                       :: normalized = .false.
    double precision, allocatable :: values(:,:)  ! n×n matrix
  end type LaplacianMatrix

contains

  !> Build the Laplacian (combinatorial or symmetric-normalized)
  function build_laplacian(g, normalized) result(lap)
    type(TensionGraph), intent(in) :: g
    logical,            intent(in) :: normalized
    type(LaplacianMatrix)          :: lap
    double precision, allocatable  :: W(:,:), deg(:)
    double precision :: di_sqrt, dj_sqrt
    integer :: n, e, i, j

    n = g%n_vertices
    lap%n = n
    lap%normalized = normalized
    allocate(lap%values(n, n))
    lap%values = 0.0d0

    if (n == 0) return

    ! Build adjacency weight matrix W
    allocate(W(n, n)); W = 0.0d0
    do e = 1, g%n_edges
      i = g%edges(e - 1)%from + 1  ! convert 0-based → 1-based
      j = g%edges(e - 1)%to   + 1
      W(i, j) = W(i, j) + g%edges(e - 1)%weight
      W(j, i) = W(j, i) + g%edges(e - 1)%weight  ! undirected
    end do

    ! Degree vector
    allocate(deg(n)); deg = 0.0d0
    do i = 1, n
      deg(i) = sum(W(i, :))
    end do

    if (.not. normalized) then
      ! L = D - W (combinatorial Laplacian)
      do i = 1, n
        do j = 1, n
          if (i == j) then
            lap%values(i, j) = deg(i)
          else
            lap%values(i, j) = -W(i, j)
          end if
        end do
      end do
    else
      ! Symmetric normalized: L = I - D^{-1/2} W D^{-1/2}
      do i = 1, n
        do j = 1, n
          if (deg(i) > 0.0d0) then
            di_sqrt = 1.0d0 / sqrt(deg(i))
          else
            di_sqrt = 0.0d0
          end if
          if (deg(j) > 0.0d0) then
            dj_sqrt = 1.0d0 / sqrt(deg(j))
          else
            dj_sqrt = 0.0d0
          end if
          if (i == j) then
            lap%values(i, j) = 1.0d0 - di_sqrt * W(i, j) * dj_sqrt
          else
            lap%values(i, j) = -di_sqrt * W(i, j) * dj_sqrt
          end if
        end do
      end do
    end if

    deallocate(W, deg)
  end function build_laplacian

  !> Free the Laplacian allocations
  subroutine laplacian_free(lap)
    type(LaplacianMatrix), intent(inout) :: lap
    if (allocated(lap%values)) deallocate(lap%values)
    lap%n = 0
  end subroutine laplacian_free

end module laplacian_mod
