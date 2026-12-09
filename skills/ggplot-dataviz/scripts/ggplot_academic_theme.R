# Reusable ggplot2 helpers for academic figures.

okabe_ito <- c(
  orange = "#E69F00",
  sky_blue = "#56B4E9",
  bluish_green = "#009E73",
  yellow = "#F0E442",
  blue = "#0072B2",
  vermillion = "#D55E00",
  reddish_purple = "#CC79A7",
  black = "#000000"
)

theme_academic <- function(base_size = 10, base_family = "sans") {
  ggplot2::theme_minimal(base_size = base_size, base_family = base_family) +
    ggplot2::theme(
      plot.title.position = "plot",
      plot.caption.position = "plot",
      plot.title = ggplot2::element_text(face = "bold", margin = ggplot2::margin(b = 6)),
      plot.subtitle = ggplot2::element_text(margin = ggplot2::margin(b = 8)),
      plot.caption = ggplot2::element_text(hjust = 0, color = "grey35", size = ggplot2::rel(0.85)),
      axis.title = ggplot2::element_text(color = "grey20"),
      axis.text = ggplot2::element_text(color = "grey25"),
      panel.grid.minor = ggplot2::element_blank(),
      panel.grid.major.x = ggplot2::element_blank(),
      legend.title = ggplot2::element_blank(),
      legend.position = "bottom"
    )
}

scale_color_okabe_ito <- function(..., values = okabe_ito) {
  ggplot2::scale_color_manual(..., values = unname(values))
}

scale_fill_okabe_ito <- function(..., values = okabe_ito) {
  ggplot2::scale_fill_manual(..., values = unname(values))
}

save_plot_publication <- function(plot,
                                  filename,
                                  width = 6.5,
                                  height = 4,
                                  units = "in",
                                  dpi = 300,
                                  bg = "white",
                                  ...) {
  ext <- tolower(tools::file_ext(filename))
  if (!ext %in% c("pdf", "svg", "png", "tiff", "tif")) {
    stop("Use a publication-friendly extension: pdf, svg, png, tiff, or tif.", call. = FALSE)
  }

  if (!dir.exists(dirname(filename))) {
    dir.create(dirname(filename), recursive = TRUE, showWarnings = FALSE)
  }

  if (ext == "pdf") {
    ggplot2::ggsave(
      filename = filename,
      plot = plot,
      width = width,
      height = height,
      units = units,
      device = grDevices::pdf,
      bg = bg,
      ...
    )
  } else {
    ggplot2::ggsave(
      filename = filename,
      plot = plot,
      width = width,
      height = height,
      units = units,
      dpi = dpi,
      bg = bg,
      ...
    )
  }

  invisible(normalizePath(filename, mustWork = TRUE))
}
