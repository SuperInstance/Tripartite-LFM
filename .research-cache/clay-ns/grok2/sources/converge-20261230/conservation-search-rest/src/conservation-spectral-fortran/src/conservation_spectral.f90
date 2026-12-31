!> Module: conservation_spectral — Top-level Conservation Spectral SDK (Fortran 2008+)
!>
!> Provides a unified interface combining graph construction, Laplacian building,
!> LAPACK-backed eigendecomposition, and conservation analysis.
!>
!> Version: 0.1.0
module conservation_spectral
  use tension_graph,     only: TensionGraph, tension_graph_create, tension_graph_free
  use laplacian_mod,     only: LaplacianMatrix, build_laplacian, laplacian_free
  use eigen_mod,         only: EigenResult, eigendecompose, eigen_free
  use conservation_mod,  only: ConservationReport, ConservationRatio, &
                               conservation_ratio, spectral_gap, cheeger_constant, &
                               report_free
  use tracker_mod,       only: AnomalyTracker, tracker_create, tracker_free, &
                               tracker_feed, tracker_check
  implicit none
  public

  ! Version constants
  integer, parameter :: CS_VERSION_MAJOR = 0
  integer, parameter :: CS_VERSION_MINOR = 1
  integer, parameter :: CS_VERSION_PATCH = 0

contains

  !> Full analysis pipeline: graph → Laplacian → eigen → conservation report
  function cs_analyze(g) result(rpt)
    type(TensionGraph), intent(in) :: g
    type(ConservationReport)       :: rpt

    type(LaplacianMatrix) :: lap
    type(EigenResult)     :: eig
    double precision, allocatable :: attrs(:)
    integer :: k, n

    n = g%n_vertices
    if (n == 0) return

    ! Build combinatorial Laplacian
    lap = build_laplacian(g, .false.)

    ! Eigendecompose
    eig = eigendecompose(lap%values, n)

    ! Get vertex attributes
    attrs = g%attributes()

    ! Compute conservation ratios for all eigenvectors
    rpt%n_ratios = n
    allocate(rpt%ratios(n))
    do k = 1, n
      rpt%ratios(k)%eigenvector_index = k - 1  ! 0-based for API compat
      rpt%ratios(k)%eigenvalue        = eig%eigenvalues(k)
      rpt%ratios(k)%ratio             = conservation_ratio(eig, attrs, k)
    end do

    ! Spectral gap
    rpt%spectral_gap = spectral_gap(eig)

    ! Cheeger constant from Fiedler vector (2nd eigenvector, index 2)
    if (n >= 2) then
      rpt%cheeger_constant = cheeger_constant(lap, eig%eigenvectors(:, 2))
    end if

    ! Cleanup
    deallocate(attrs)
    call laplacian_free(lap)
    call eigen_free(eig)
  end function cs_analyze

  !> Compute a hex fingerprint from eigenvalues
  function cs_fingerprint(eigenvalues) result(fp)
    double precision, intent(in) :: eigenvalues(:)
    character(len=:), allocatable :: fp
    character(len=16) :: hex_chars
    character(len=:), allocatable :: buf
    integer :: n, i, pos, chunk
    integer(8) :: bits, val, chunk_mask
    character(len=16), parameter :: hx = '0123456789abcdef'

    n = size(eigenvalues)
    if (n == 0) then
      fp = ''
      return
    end if

    allocate(character(len=n*16) :: buf)
    pos = 0
    do i = 1, n
      ! Transfer double bits to integer for mixing
      bits = transfer(eigenvalues(i), bits)
      bits = ieor(bits, ishft(bits, -33))
      val = bits * int(z'ff51afd7ed558ccd', 8)
      val = ieor(val, ishft(val, -33))
      val = val * int(z'c4ceb9fe1a85ec53', 8)
      val = ieor(val, ishft(val, -33))

      do chunk = 15, 0, -1
        chunk_mask = int(iand(ishft(val, -chunk*4), int(15, 8)), 8) + 1
        pos = pos + 1
        buf(pos:pos) = hx(chunk_mask:chunk_mask)
      end do
    end do
    fp = buf(1:pos)
    deallocate(buf)
  end function cs_fingerprint

end module conservation_spectral
