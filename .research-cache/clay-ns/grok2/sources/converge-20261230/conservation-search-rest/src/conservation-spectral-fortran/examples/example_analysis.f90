!> Example: Conservation spectral analysis of musical harmony
program example_analysis
  use conservation_spectral
  implicit none

  type(TensionGraph)       :: g
  type(ConservationReport) :: rpt
  type(AnomalyTracker)     :: trk
  type(LaplacianMatrix)    :: lap
  type(EigenResult)        :: eig
  integer :: i, status

  print '(a)', '=== Conservation Spectral SDK - Fortran Edition ==='
  print '(a)', '=== Version 0.1.0 ==='
  print '(a)', ''

  ! Build a tonal graph: C major → G major → F major progression
  print '(a)', 'Building tonal tension graph (12 chromatic pitch classes)...'
  g = tension_graph_create(12)

  ! Pitch classes: C=0, C#=1, D=2, ..., B=11
  do i = 0, 11
    call g%add_vertex(i, dble(i))
  end do

  ! Fifth relationships (strongest tonal connection)
  call g%add_edge(0,  7, 3.0d0)   ! C→G
  call g%add_edge(7,  2, 3.0d0)   ! G→D
  call g%add_edge(2,  9, 3.0d0)   ! D→A
  call g%add_edge(9,  4, 3.0d0)   ! A→E
  call g%add_edge(4, 11, 3.0d0)   ! E→B
  call g%add_edge(11, 6, 2.5d0)   ! B→F#
  call g%add_edge(6,  1, 2.0d0)   ! F#→C#
  call g%add_edge(1,  8, 1.5d0)   ! C#→G#
  call g%add_edge(8,  3, 1.0d0)   ! G#→D#
  call g%add_edge(3, 10, 0.8d0)   ! D#→A#
  call g%add_edge(10, 5, 2.0d0)   ! A#→F
  call g%add_edge(5,  0, 2.5d0)   ! F→C (circle completes)

  ! Major third relationships
  call g%add_edge(0, 4, 2.0d0)    ! C→E
  call g%add_edge(7, 11, 2.0d0)   ! G→B
  call g%add_edge(5, 9, 2.0d0)    ! F→A

  ! Minor third relationships
  call g%add_edge(0, 3, 1.5d0)    ! C→Eb
  call g%add_edge(7, 10, 1.5d0)   ! G→Bb

  print '(a,i0)', '  Vertices: ', g%n_vertices
  print '(a,i0)', '  Edges:    ', g%n_edges
  print '(a)', ''

  ! Build Laplacian
  print '(a)', 'Building combinatorial Laplacian...'
  lap = build_laplacian(g, .false.)
  print '(a)', '  L = D - W  (12×12 dense matrix)'
  print '(a)', ''

  ! Eigendecomposition via LAPACK
  print '(a)', 'Computing eigendecomposition (LAPACK dsyev)...'
  eig = eigendecompose(lap%values, 12)
  print '(a)', '  Eigenvalues (ascending):'
  do i = 1, 12
    print '(a,i2.2,a,f12.6)', '    λ_', i, ' = ', eig%eigenvalues(i)
  end do
  print '(a)', ''

  ! Full analysis
  print '(a)', 'Running conservation analysis...'
  rpt = cs_analyze(g)
  print '(a,f12.6)', '  Spectral gap:     ', rpt%spectral_gap
  print '(a,f12.6)', '  Cheeger constant: ', rpt%cheeger_constant
  print '(a)', ''

  print '(a)', '  Conservation ratios per eigenvector:'
  do i = 1, min(rpt%n_ratios, 6)
    print '(a,i2,a,f10.4,a,f12.6)', '    ev-', rpt%ratios(i)%eigenvector_index, &
      ': λ=', rpt%ratios(i)%eigenvalue, '  ratio=', rpt%ratios(i)%ratio
  end do
  print '(a)', ''

  ! Tracker demo
  print '(a)', 'Anomaly tracker demo (window=5)...'
  trk = tracker_create(5)

  ! Feed eigenvalue gaps as observations
  do i = 1, 5
    status = tracker_feed(trk, eig%eigenvalues(i+1) - eig%eigenvalues(i))
    print '(a,i1,a,i0)', '    Observation ', i, ': status = ', status
  end do
  print '(a,es12.4)', '  Baseline mean: ', trk%baseline_mean
  print '(a,es12.4)', '  Baseline std:  ', trk%baseline_std
  print '(a)', ''

  ! Feed a sudden jump
  status = tracker_feed(trk, rpt%spectral_gap)
  print '(a,i0)', '  After spectral gap feed: status = ', status, &
    ' (0=nominal, 1=warning, 2=critical)'
  print '(a)', ''

  ! Cleanup
  call report_free(rpt)
  call eigen_free(eig)
  call laplacian_free(lap)
  call tracker_free(trk)
  call tension_graph_free(g)

  print '(a)', 'Analysis complete. All resources freed.'
  print '(a)', ''
  print '(a)', 'Fortran + LAPACK: the gold standard in numerical computing.'

end program example_analysis
