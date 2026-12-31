!> Module: eigen_mod — LAPACK-backed eigendecomposition
module eigen_mod
  implicit none
  private

  public :: EigenResult, eigendecompose, eigen_free

  !> Eigendecomposition result
  type :: EigenResult
    integer                       :: n = 0
    double precision, allocatable :: eigenvalues(:)    ! length n, sorted ascending
    double precision, allocatable :: eigenvectors(:,:)  ! n×n, column j = eigenvector j
  end type EigenResult

contains

  !> Full eigendecomposition via LAPACK dsyev
  !> Input: symmetric matrix A(n,n). Returns all eigenvalues & eigenvectors.
  function eigendecompose(A, n) result(eig)
    integer,          intent(in) :: n
    double precision, intent(in) :: A(n, n)
    type(EigenResult)            :: eig

    double precision, allocatable :: work(:), matrix(:,:)
    integer :: lwork, info, i, j

    eig%n = n
    allocate(eig%eigenvalues(n))
    allocate(eig%eigenvectors(n, n))

    if (n == 0) return

    ! dsyev overwrites input — copy it
    matrix = A

    ! Query optimal work size
    allocate(work(1))
    lwork = -1
    call dsyev('V', 'U', n, matrix, n, eig%eigenvalues, work, lwork, info)
    lwork = int(work(1))
    deallocate(work)
    allocate(work(lwork))

    ! Actual eigendecomposition
    call dsyev('V', 'U', n, matrix, n, eig%eigenvalues, work, lwork, info)

    ! dsyev returns eigenvectors as columns of matrix
    eig%eigenvectors = matrix

    deallocate(work, matrix)
  end function eigendecompose

  !> Free eigenresult allocations
  subroutine eigen_free(eig)
    type(EigenResult), intent(inout) :: eig
    if (allocated(eig%eigenvalues))  deallocate(eig%eigenvalues)
    if (allocated(eig%eigenvectors)) deallocate(eig%eigenvectors)
    eig%n = 0
  end subroutine eigen_free

end module eigen_mod
