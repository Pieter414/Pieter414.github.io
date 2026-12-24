/*
* Greedy Navigation
*
* http://codepen.io/lukejacksonn/pen/PwmwWV
*
*/

var $nav = $('#site-nav');
var $btn = $('#site-nav button');
var $vlinks = $('#site-nav .visible-links');
var $vlinks_persist_tail = $vlinks.children("*.persist.tail");
var $hlinks = $('#site-nav .hidden-links');

function updateNav() {
  // Link widths change at responsive font and spacing breakpoints.
  if ($vlinks_persist_tail.length) {
    $hlinks.children().insertBefore($vlinks_persist_tail);
  } else {
    $hlinks.children().appendTo($vlinks);
  }

  if ($vlinks.width() > $nav.width()) {
    $btn.removeClass('hidden');
    var availableSpace = $nav.width() - $btn.outerWidth() - 12;
    while ($vlinks.width() > availableSpace && $vlinks.children(':not(.persist)').length) {
      $vlinks.children(':not(.persist)').last().prependTo($hlinks);
    }
  } else {
    $btn.addClass('hidden').removeClass('close');
    $hlinks.addClass('hidden');
  }
  $btn.attr('count', $hlinks.children().length);

  // update masthead height and the body/sidebar top padding
  var mastheadHeight = $('.masthead').height();
  $('body').css('padding-top', mastheadHeight + 'px');
  if ($(".author__urls-wrapper button").is(":visible")) {
    $(".sidebar").css("padding-top", "");
  } else {
    $(".sidebar").css("padding-top", mastheadHeight + "px");
  }

}

// Window listeners

$(window).on('resize', function () {
  updateNav();
});
screen.orientation.addEventListener("change", function () {
  updateNav();
});

$btn.on('click', function () {
  $hlinks.toggleClass('hidden');
  $(this).toggleClass('close');
});

$nav.on('click', 'a[href]', function () {
  $hlinks.addClass('hidden');
  $btn.removeClass('close');
});

updateNav();
