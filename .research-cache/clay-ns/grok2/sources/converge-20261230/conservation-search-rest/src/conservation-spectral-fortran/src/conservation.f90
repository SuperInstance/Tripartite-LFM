!> Module: conservation_mod — Conservation analysis via spectral methods
module conservation_mod
  use eigen_mod, only: EigenResult
  use laplacian_mod, only: LaplacianMatrix
  implicit none
  private

  public :: ConservationRatio, ConservationReport
  public :: conservation_ratio, spectral_gap, cheeger_constant
  public :: report_free

  !> Single conservation ratio for one eigenvector
  type :: ConservationRatio
    integer          :: eigenvector_index = 0
    double precision :: eigenvalue        = 0.0d0
    double precision :: ratio             = 0.0d0
  end type ConservationRatio

  !> Full conservation report
  type :: ConservationReport
    double precision                     :: spectral_gap     = 0.0d0
    double precision                     :: cheeger_constant = 0.0d0
    integer                              :: n_ratios         = 0
    type(ConservationRatio), allocatable :: ratios(:)
  end type ConservationReport

contains

  !> Conservation ratio: variance of gradient of attribute projected onto eigenvector
  pure function conservation_ratio(eig, attrs, ev_idx) result(ratio)
    type(EigenResult), intent(in) :: eig
    double precision,  intent(in) :: attrs(:)
    integer,           intent(in) :: ev_idx
    double precision               :: ratio

    double precision, allocatable :: projection(:), gradient(:)
    double precision :: mean_val, var_val, d
    integer :: n, i

    n = eig%n
    if (n < 2 .or. size(attrs) < n) then
      ratio = -1.0d0
      return
    end if

    ! Project attributes onto eigenvector
    allocate(projection(n))
    do i = 1, n
      projection(i) = attrs(i) * eig%eigenvectors(i, ev_idx)
    end do

    ! Gradient (finite differences)
    allocate(gradient(n - 1))
    do i = 1, n - 1
      gradient(i) = projection(i + 1) - projection(i)
    end do

    ! Variance of gradient
    mean_val = sum(gradient) / dble(n - 1)
    var_val = 0.0d0
    do i = 1, n - 1
      d = gradient(i) - mean_val
      var_val = var_val + d * d
    end do
    var_val = var_val / dble(n - 1)

    ratio = var_val
    deallocate(projection, gradient)
  end function conservation_ratio

  !> Spectral gap: largest gap between consecutive eigenvalues
  pure function spectral_gap(eig) result(gap)
    type(EigenResult), intent(in) :: eig
    double precision               :: gap
    double precision :: g
    integer :: i

    gap = 0.0d0
    if (eig%n < 2) return
    do i = 1, eig%n - 1
      g = eig%eigenvalues(i + 1) - eig%eigenvalues(i)
      if (g > gap) gap = g
    end do
  end function spectral_gap

  !> Cheeger constant approximation from Fiedler vector
  function cheeger_constant(lap, fiedler) result(h)
    type(LaplacianMatrix), intent(in) :: lap
    double precision,      intent(in) :: fiedler(:)
    double precision                   :: h

    integer :: n, i, j
    double precision :: cut_size, vol_s, total_vol, vol_comp, min_vol
    logical, allocatable :: in_s(:)

    n = lap%n
    if (n == 0) then; h = 0.0d0; return; end if

    allocate(in_s(n))
    do i = 1, n
      in_s(i) = (fiedler(i) < 0.0d0)
    end do

    cut_size = 0.0d0
    vol_s    = 0.0d0
    do i = 1, n
      if (in_s(i)) then
        vol_s = vol_s + lap%values(i, i)  ! degree
        do j = 1, n
          if (i /= j .and. in_s(i) .and. .not. in_s(j)) then
            cut_size = cut_size - lap%values(i, j)  ! -L_ij = W_ij for i≠j
          end if
        end do
      end if
    end do

    total_vol = 0.0d0
    do i = 1, n
      total_vol = total_vol + lap%values(i, i)
    end do

    vol_comp = total_vol - vol_s
    min_vol  = min(vol_s, vol_comp)

    deallocate(in_s)

    if (min_vol < 1.0d-15) then
      h = 0.0d0
    else
      h = cut_size / min_vol
    end if
  end function cheeger_constant

  !> Free report allocations
  subroutine report_free(rpt)
    type(ConservationReport), intent(inout) :: rpt
    if (allocated(rpt%ratios)) deallocate(rpt%ratios)
    rpt%n_ratios = 0
  end subroutine report_free

end module conservation_mod
