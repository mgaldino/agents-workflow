#!/usr/bin/env Rscript

args <- commandArgs(trailingOnly = TRUE)

if (length(args) != 1) {
  stop("Usage: Rscript check_plot_artifact.R path/to/figure.pdf", call. = FALSE)
}

path <- args[[1]]

if (!file.exists(path)) {
  stop("File does not exist: ", path, call. = FALSE)
}

info <- file.info(path)
ext <- tolower(tools::file_ext(path))
allowed <- c("pdf", "svg", "png", "tiff", "tif")

if (!ext %in% allowed) {
  stop("Unexpected figure extension: .", ext, ". Expected one of: ", paste(allowed, collapse = ", "), call. = FALSE)
}

if (is.na(info$size) || info$size <= 0) {
  stop("File is empty: ", path, call. = FALSE)
}

message("OK: ", normalizePath(path, mustWork = TRUE))
message("Format: .", ext)
message("Size: ", format(info$size, big.mark = ","), " bytes")

if (ext %in% c("png", "tiff", "tif") && info$size < 10000) {
  warning("Raster file is unusually small; verify dimensions and content manually.", call. = FALSE)
}
