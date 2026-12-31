# Makefile for Conservation Spectral SDK — Fortran Edition

FC      = gfortran
FFLAGS  = -O2 -Wall -Wextra -std=f2008 -fcheck=all
LDFLAGS = -llapack -lblas

SRCDIR  = src
TESTDIR = tests
EXAMDIR = examples
BUILDDIR = build

SRCS = $(SRCDIR)/tension_graph.f90 \
       $(SRCDIR)/laplacian.f90 \
       $(SRCDIR)/eigen.f90 \
       $(SRCDIR)/conservation.f90 \
       $(SRCDIR)/tracker.f90 \
       $(SRCDIR)/conservation_spectral.f90

OBJS = $(BUILDDIR)/tension_graph.o \
       $(BUILDDIR)/laplacian.o \
       $(BUILDDIR)/eigen.o \
       $(BUILDDIR)/conservation.o \
       $(BUILDDIR)/tracker.o \
       $(BUILDDIR)/conservation_spectral.o

.PHONY: all lib test example clean

all: lib test example

$(BUILDDIR):
	mkdir -p $(BUILDDIR)

# Compile order matters (module dependencies)
$(BUILDDIR)/tension_graph.o: $(SRCDIR)/tension_graph.f90 | $(BUILDDIR)
	$(FC) $(FFLAGS) -c $< -o $@ -J$(BUILDDIR)

$(BUILDDIR)/laplacian.o: $(SRCDIR)/laplacian.f90 $(BUILDDIR)/tension_graph.o | $(BUILDDIR)
	$(FC) $(FFLAGS) -c $< -o $@ -I$(BUILDDIR) -J$(BUILDDIR)

$(BUILDDIR)/eigen.o: $(SRCDIR)/eigen.f90 | $(BUILDDIR)
	$(FC) $(FFLAGS) -c $< -o $@ -J$(BUILDDIR)

$(BUILDDIR)/conservation.o: $(SRCDIR)/conservation.f90 $(BUILDDIR)/eigen.o $(BUILDDIR)/laplacian.o | $(BUILDDIR)
	$(FC) $(FFLAGS) -c $< -o $@ -I$(BUILDDIR) -J$(BUILDDIR)

$(BUILDDIR)/tracker.o: $(SRCDIR)/tracker.f90 | $(BUILDDIR)
	$(FC) $(FFLAGS) -c $< -o $@ -J$(BUILDDIR)

$(BUILDDIR)/conservation_spectral.o: $(SRCDIR)/conservation_spectral.f90 \
    $(BUILDDIR)/tension_graph.o $(BUILDDIR)/laplacian.o $(BUILDDIR)/eigen.o \
    $(BUILDDIR)/conservation.o $(BUILDDIR)/tracker.o | $(BUILDDIR)
	$(FC) $(FFLAGS) -c $< -o $@ -I$(BUILDDIR) -J$(BUILDDIR)

lib: $(OBJS)
	@echo "Library modules built in $(BUILDDIR)/"

$(BUILDDIR)/libcspectral.a: $(OBJS)
	ar rcs $@ $^

test: $(BUILDDIR)/libcspectral.a $(TESTDIR)/test_chords.f90
	$(FC) $(FFLAGS) $(TESTDIR)/test_chords.f90 -o $(BUILDDIR)/test_chords \
		-I$(BUILDDIR) $(BUILDDIR)/libcspectral.a $(LDFLAGS)
	@echo ""
	@echo "--- Running tests ---"
	@LD_LIBRARY_PATH=/usr/lib/x86_64-linux-gnu $(BUILDDIR)/test_chords

example: $(BUILDDIR)/libcspectral.a $(EXAMDIR)/example_analysis.f90
	$(FC) $(FFLAGS) $(EXAMDIR)/example_analysis.f90 -o $(BUILDDIR)/example_analysis \
		-I$(BUILDDIR) $(BUILDDIR)/libcspectral.a $(LDFLAGS)
	@echo ""
	@echo "--- Running example ---"
	@LD_LIBRARY_PATH=/usr/lib/x86_64-linux-gnu $(BUILDDIR)/example_analysis

clean:
	rm -rf $(BUILDDIR)
