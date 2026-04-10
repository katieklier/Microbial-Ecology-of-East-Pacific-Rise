>colors = c("royalblue1", "plum", "palegreen4")
> depths <- c("450m", "500m", "550m", "625m", "1000m", "2473m", "2476m", "2490m", "2500m", "2750m")
> Filter_sizes <- c("0.03", "0.1", "0.65")
> Values <- matrix(c(12.004637, 18.854958, 24.695492, 0, 18.27158, 22.267183, 9.191187, 5.2156897, 5.5831923, 1.1657777, 1.9764026, 2.5951598, 1.6149389, 0.93189085, 0, 3.6553972, 0, 3.369876, 2.0116394, 0, 0.3439962, 0.6531509, 0.28354552, 0.48909485, 0.18304344, 1.6651034, 1.7505199, 1.0889045, 1.0618641, 0.69370455), nrow = 3, ncol = 10, byrow =TRUE)

> barplot(Values, main = "Viral", names.arg = depths,
+         xlab = "Filter_sizes", ylab = "Percent reads",
+         col = colors, beside = TRUE, ylim = c(0, 25))

> legend("topright", Filter_sizes, cex = 1.0, fill = colors)
> axis(2, at = seq(0, 30, by = 1))
